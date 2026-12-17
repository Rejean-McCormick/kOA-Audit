"""Minimized, loopback-only projection of an existing KSM synthetic readback.
No owner execution, credentials, network queries, status changes or file writes.
"""
from pathlib import Path
from datetime import datetime
import json
import hashlib
import os

FORMAT = "koa.ksm.local-observation.v1"
REL = "src/data/ksm-scenario-alignment.v1.json"
AUDIT_REL = "docs/data/ksm-scenario-alignment.v1.json"
DEFAULT_MOSAIC = r"C:\mycode\kOA-Linux\Koali_Scenario_Mosaic"
TRANSITIONS = {"PENDING":{"IN_PROGRESS"}, "IN_PROGRESS":{"ESCALATED","ON_HOLD","COMPLETED"},
               "ESCALATED":{"IN_PROGRESS","COMPLETED"}, "ON_HOLD":{"IN_PROGRESS"}, "COMPLETED":set()}

def need(condition):
    if not condition:
        raise ValueError("KSM observation invalid")
def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))
def indexed(rows, field):
    need(isinstance(rows,list))
    result={x[field]:x for x in rows}
    need(len(result)==len(rows))
    return result

def validate(root, mosaic):
    rb=(mosaic/REL).read_bytes()
    need(rb==(root/AUDIT_REL).read_bytes())
    registry=json.loads(rb)
    need(registry["format"]=="koa.ksm.scenario-alignment.v1" and registry["universe"]=="koali-scenario-mosaic")
    graph=read(root/"docs/data/focus-paths.json")
    need(all(registry["architecture"][k]==graph[k] for k in ("owner_repository","owner_commit","source_sha256")))
    refs={(p["id"],"node",n["id"]) for p in graph["paths"] for n in p["spine"]}
    refs|={(p["id"],"link",e["from"]+">"+e["to"]) for p in graph["paths"] for e in p["spine_links"]}
    refs|={(p["id"],"branch",b["id"]) for p in graph["paths"] for b in p["branches"]}
    repos={r["repo"]:r["slug"] for r in read(root/"docs/data/ecosystem.json")["repositories"]}
    wmap=indexed(registry["worlds"],"world_key")
    detail=read(mosaic/"src/data/ksm-world-detail.v1.json")
    need(detail["format"]=="ksm.world.detail.v1" and detail["classification"]=="synthetic_editorial")
    dmap=indexed(detail["worlds"],"world_key")
    catalog=indexed(read(mosaic/"src/data/mosaic-worlds.v1.json"),"world_key")
    need(len(wmap)==13 and wmap.keys()==dmap.keys()==catalog.keys())
    for key,r in wmap.items():
        need(r["title"]=={lang:catalog[key][lang]["title"] for lang in ("fr","en")})
        need(all((a["path"],a["kind"],a["ref"]) in refs for a in r["relations"]))
        need(all(repos.get(a["repo"])==a["slug"] for a in r["apps"]))
        need(r["stages"]==len(dmap[key]["checkpoints"]) and r["tasks"]==sum(len(c["tasks"]) for c in dmap[key]["checkpoints"]))
    report=read(mosaic/"integration/runtime/0.10.0/data/campaign-report.json")
    need(report["classification"]=="synthetic_demo_fixture" and report["campaign_version"]=="0.10.1" and report["universe"]=="koali-scenario-mosaic" and report["all_task_events_verified"] is True)
    date=datetime.fromisoformat(report["captured_at"].replace("Z","+00:00"));need(date.tzinfo is not None)
    rmap=indexed(report["worlds"],"world");need(rmap.keys()==dmap.keys())
    rows=[]; expected=observed=skipped=0
    for key,d in dmap.items():
        w=rmap[key]; checkpoints=indexed(w["checkpoints"],"checkpoint"); dc=indexed(d["checkpoints"],"key")
        need(checkpoints.keys()==dc.keys())
        count=n_tasks=n_skipped=0
        for ck,c in dc.items():
            rc=checkpoints[ck];need(rc["case_status"]=="resolved")
            tmap=indexed(rc["tasks"],"step");need(tmap.keys()==indexed(c["tasks"],"step").keys())
            for task in tmap.values():
                n_tasks+=1
                edges=task["transitions"]
                need(task["status"]=="COMPLETED" and type(task["event_count"]) is int and task["event_count"]==len(edges)>=2)
                status="PENDING"
                for edge in edges:
                    need(type(edge) is list and len(edge)==2 and edge[0]==status and edge[1] in TRANSITIONS[status])
                    status=edge[1]
                need(status=="COMPLETED")
                hold=["IN_PROGRESS","ON_HOLD"] in edges and ["ON_HOLD","IN_PROGRESS"] in edges
                esc=["IN_PROGRESS","ESCALATED"] in edges
                planned=task["planned_detour"]
                missed=planned and not hold and esc
                need(type(planned) is bool and task["detour_observed"] is hold and task["detour_not_observed_with_escalation"] is missed)
                expected+=int(planned);observed+=int(planned and hold);skipped+=int(missed);n_skipped+=int(missed)
                count+=len(edges)
        need(w["publication_count"]==count)
        rows.append(dict(world_key=key,resolved=len(dc),tasks_completed=n_tasks,events=count,skipped_detours=n_skipped))
    totals=dict(worlds=len(rows),resolved=sum(r["resolved"] for r in rows),tasks_completed=sum(r["tasks_completed"] for r in rows),
                events=sum(r["events"] for r in rows),expected_detours=expected,observed_detours=observed,skipped_detours=skipped)
    need((totals["worlds"],totals["resolved"],totals["tasks_completed"],expected)==(13,70,153,13))
    need(report["totals"]==dict(worlds=13,checkpoints=70,tasks=153,verified_native_events=totals["events"],detours_expected=expected,detours_observed=observed,detours_not_observed_with_escalation=skipped))
    need(report["all_planned_detours_observed"] is (observed==expected))
    return dict(format=FORMAT,local_only=True,state="verified",registry_sha256=hashlib.sha256(rb).hexdigest(),captured_at=date.isoformat(),report_version="0.10.1",worlds=rows,totals=totals)

def observe(root, mosaic=None):
    try:
        return validate(Path(root), Path(mosaic or os.environ.get("KSM_MOSAIC_ROOT") or DEFAULT_MOSAIC))
    except FileNotFoundError:
        state="unavailable"
    except (ValueError, TypeError, KeyError, OSError, AttributeError, OverflowError):
        state="invalid"
    return dict(format=FORMAT,local_only=True,state=state)
