from datetime import timedelta

import pytest
from fastapi import HTTPException

from konfid.schemas import (
    AccessRequest, DelegationCreate, GrantCreate, PrincipalCreate, ResourceClassCreate,
)
from konfid.services import access, directory
from konfid.utils import utcnow


@pytest.fixture
def reviewer(db):
    tenant = "org-a"
    actor = directory.create_principal(db, PrincipalCreate(tenant=tenant))
    for org in (tenant, "org-b"):
        access.create_resource_class(db, ResourceClassCreate(
            tenant=org, owner_system="pmo-simulation", name="PMO.AGGREGATE",
            supported_actions=["report.read", "report.export"],
        ))
    access.create_grant(db, GrantCreate(
        tenant=tenant, subject_ref=actor.id, actions=["report.read"],
        resource_classes=["PMO.AGGREGATE"], scope={"organization": tenant, "project":"survey-1"},
        constraints={"max_rows": 5, "no_export": True, "audit_level": "full"},
        valid_until=utcnow()+timedelta(hours=1),
    ), "svc:simulation")
    return actor.id


def decision(db, actor, *, tenant="org-a", action="report.read", scope=None, count=1):
    return access.evaluate_access(db, AccessRequest(
        request_id="pmo-synthetic", tenant=tenant, actor=actor, action=action,
        resource={"owner": "pmo-simulation", "class":"PMO.AGGREGATE"},
        scope=scope if scope is not None else {"organization":tenant, "project":"survey-1"},
        context={"requested_count":count},
    ))


def test_scoped_read_emits_obligations(db, reviewer):
    response = decision(db, reviewer, count=5)
    assert response.decision == "ALLOW"
    assert {"type":"no_export"} in response.obligations
    assert {"type":"max_rows", "value":5} in response.obligations
    assert {"type":"audit", "level":"full"} in response.obligations


@pytest.mark.parametrize("request_args", [
    {"tenant":"org-b"},
    {"action":"report.export"},
    {"count":6},
    {"scope":{"organization":"org-a"}},
    {"scope":{"organization":"org-a", "project":"survey-2"}},
    {"scope":{"organization":"org-a", "project":["survey-1","survey-2"]}},
])
def test_out_of_scope_or_over_limit_is_denied(db, reviewer, request_args):
    assert decision(db, reviewer, **request_args).decision == "DENY"


def test_delegation_cannot_outlive_grant(db, reviewer):
    recipient = directory.create_principal(db, PrincipalCreate(tenant="org-a"))
    with pytest.raises(HTTPException) as error:
        access.create_delegation(db, DelegationCreate(
            tenant="org-a", from_principal=reviewer, to_principal=recipient.id,
            actions=["report.read"], resource_classes=["PMO.AGGREGATE"],
            scope={"organization":"org-a", "project":"survey-1"},
            valid_until=utcnow()+timedelta(hours=2), reason="synthetic coverage",
        ), "svc:simulation")
    assert error.value.status_code == 403
    assert error.value.detail == "DELEGATION_EXCEEDS_AUTHORITY_DURATION"


def simulated_view(db, actor, cohort, *, tenant="org-a", export=False):
    """One fixed synthetic cohort. Enforce obligations at the point of disclosure.

    No arbitrary filters, identifiers or individual rows in the returned view.
    The threshold is for this test only and gives no anonymity guarantee.
    """
    if set(cohort) != {"a", "b", "c", "d", "e"}:
        raise PermissionError("Unexpected cohort")
    if any(row.get("consent") is not True for row in cohort.values()):
        raise PermissionError("Consent missing or withdrawn")
    values = [row.get("minutes") for row in cohort.values()]
    if any(type(value) is not int or not 0 <= value <= 480 for value in values):
        raise ValueError("Missing or invalid measure")
    result = decision(db, actor, tenant=tenant, count=len(values))
    if result.decision != "ALLOW":
        raise PermissionError("Access denied")
    obligations = {entry["type"]: entry for entry in result.obligations}
    if set(obligations) != {"max_rows", "no_export", "audit"}:
        raise PermissionError("Unsupported obligations")
    if export or len(values) > obligations["max_rows"]["value"]:
        raise PermissionError("Scope exceeded")
    if obligations["audit"]["level"] != "full" or not result.decision_id:
        raise PermissionError("No audit reference")
    return {"count": len(values), "mean_minutes": sum(values) / len(values)}


@pytest.fixture
def cohort():
    return {key: {"minutes": minutes, "consent": True}
            for key, minutes in zip("abcde", (20, 30, 40, 50, 60))}


def test_projection_has_only_aggregate_values(db, reviewer, cohort):
    assert simulated_view(db, reviewer, cohort) == {"count": 5, "mean_minutes": 40}


def test_projection_blocks_export(db, reviewer, cohort):
    with pytest.raises(PermissionError):
        simulated_view(db, reviewer, cohort, export=True)


def test_projection_blocks_other_org(db, reviewer, cohort):
    with pytest.raises(PermissionError):
        simulated_view(db, reviewer, cohort, tenant="org-b")


def test_projection_blocks_smaller_group(db, reviewer, cohort):
    cohort.pop("a")
    with pytest.raises(PermissionError):
        simulated_view(db, reviewer, cohort)


def test_projection_blocks_withdrawal_after_read(db, reviewer, cohort):
    simulated_view(db, reviewer, cohort)
    cohort["b"]["consent"] = False
    with pytest.raises(PermissionError):
        simulated_view(db, reviewer, cohort)


def test_projection_blocks_missing_measure(db, reviewer, cohort):
    del cohort["c"]["minutes"]
    with pytest.raises(ValueError):
        simulated_view(db, reviewer, cohort)
