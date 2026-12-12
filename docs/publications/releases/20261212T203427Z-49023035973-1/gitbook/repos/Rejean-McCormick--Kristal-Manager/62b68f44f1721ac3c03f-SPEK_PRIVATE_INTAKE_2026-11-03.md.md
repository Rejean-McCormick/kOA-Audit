<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Manager/blob/23e624cc29da20c3645859eba48f5a56af12da19/docs/SPEK_PRIVATE_INTAKE_2026-11-03.md | commit: 23e624cc29da20c3645859eba48f5a56af12da19 | SHA-256: c0bc2465de61fb932e069426b85045f7b4fcca6421696f5165c1be520d66a4bf -->

# Réception du paquet privé Spek dans Kristal-Manager

`python -m kristal_manager.private_spek_intake --lock ... --graph ... --identity-map ...`

Contrôle en lecture seule de l'empreinte du graphe canonique v11, des
correspondances historiques `by_kind.A`, des identifiants référencés par les
champs et de la cohérence des relations déclarées. Refuse tout paquet qui
s'auto-attribue une approbation. Ne qualifie pas la vérité scientifique et ne
modifie pas le canon. Ne remplace **aucun** contrôle C1/C2/C3.
