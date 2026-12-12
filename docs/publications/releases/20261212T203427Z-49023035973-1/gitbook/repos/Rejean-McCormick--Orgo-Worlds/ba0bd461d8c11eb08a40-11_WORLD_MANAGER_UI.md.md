<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo-Worlds/blob/9a7f43ff26a36162ac450d0163758e9cd49004fa/docs/Technical-Reference/Worlds/11_WORLD_MANAGER_UI.md | commit: 9a7f43ff26a36162ac450d0163758e9cd49004fa | SHA-256: 018203f1df47e10fe8d4957fe63ae36fa451cd01d6462374690220748cb22ddd -->

# World Manager UI

Deux clients sont fournis :

1. `/worlds` dans Next.js : catalogue, création, métriques, releases, promotion, memberships, archive.
2. `Orgo_World_Manager.pyw` : client Tkinter utilisant la même API HTTP, avec login local en mémoire, sans accès DB et sans stockage persistant du mot de passe ni du bearer token.

Le `WorldSwitcher` est visible dans la topbar runtime. Changer de World fait une navigation complète vers `/w/{key}/...`; le token de session est conservé en `sessionStorage` pour reprendre la session sans partager le token entre onglets ou sur disque.
