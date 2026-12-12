<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion/blob/9a06efa4d85332604a41e69646da74e82a3bfda0/docs/LOCAL_PORTS_C0.md | commit: 9a06efa4d85332604a41e69646da74e82a3bfda0 | SHA-256: ea2225d19c34e8d752cf61cde87365cae038e3277943b8ba43d6bc73f0baca9c -->

# Ports locaux Konnaxion (C0)

Web `21130`; API Django `21131`; Koali-managed web `21134` and API `21135`.

The local Docker publication is `127.0.0.1:21131:8000`, keeping the container port `8000`. The Konnaxion frontend proxies to `http://127.0.0.1:21131/api`. These are developer-host ports, not production or publicly exposed ports.

Interaction Kernel: Orgo -> Konnaxion ingress is `/api/integrations/ik/konnaxion/interactions/`. Konnaxion -> Orgo output is `/api/v3/ik/interactions` through `IK_ORGO_INTERACTIONS_URL` when configured. Do not enable a bridge automatically: tokens, HTTPS and organization scoping remain mandatory. If Orgo runs inside Docker, `host.docker.internal:21131` needs separate network verification and an appropriate firewall policy.

Do not bulk-replace `8000` in Docker service DNS, nor the remote-droplet Agent `8765`.
