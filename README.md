# StudioMesh — Open Agentic Creative Production Web

> Built for **Open Agentic Web Challenge** (Cognizant AI Lab · Mozilla · MIT NANDA · AWS · $10,000 Prize Pool + Mozilla Otari Credits · Deadline: **Jan 11, 2027**)  
> **Live Demo (HTTPS)**: https://haner199022.github.io/studiomesh-agentic-web/  
> **Site A Manifest**: https://haner199022.github.io/studiomesh-agentic-web/site-a-director/agent-manifest.json  
> **Site B Peer Manifest**: https://haner199022.github.io/studiomesh-agentic-web/site-b-pricing-peer/agent-manifest.json

## MVP Profile 0.3 Conformance Checklist

- **Public Machine-Readable Manifests (CORS `*`)**:
  - Root Discovery: [agent-manifest.json](./agent-manifest.json)
  - Site A (Caller — Creative Director): [site-a-director/agent-manifest.json](./site-a-director/agent-manifest.json)
  - Site B (Peer — Video Pipeline & Pricing): [site-b-pricing-peer/agent-manifest.json](./site-b-pricing-peer/agent-manifest.json)
- **Portable Declarative Neuro SAN Networks (Resolved Data-Only JSON)**:
  - Site A Network: [site-a-director/networks/creative-director.json](./site-a-director/networks/creative-director.json) (`director_orchestrator` + `brief_decoder`, `storyboard_architect`, `compliance_auditor`)
  - Site B Peer Network: [site-b-pricing-peer/networks/production-pricing-peer.json](./site-b-pricing-peer/networks/production-pricing-peer.json) (`pipeline_router` + `prompt_translator`, `cost_estimator`)
- **Zero-Backend Browser Runtime**: [site-a-director/index.html](./site-a-director/index.html) (auto-redirected from root [index.html](./index.html))
- **Explicit Cross-Site User Consent Gate**: Halts before contacting Site B and fails closed if declined.
- **`sly_data` Deny-by-Default Firewall**: Visually enforces isolation of private fields (`client_budget_cap`, `visitor_byok_key`, `brand_guidelines`) across origin boundaries while allowing only declared allowlist fields (`deliverable_specs`, `aspect_ratio`).
- **Pluggable Inference**: Deterministic sandbox mode out-of-the-box for zero-friction judging + optional tab-memory **Visitor BYOK** (OpenAI / Mozilla Otari / OpenRouter).

## Run Locally (True Dual-Origin CORS Testing)

```bash
python3 run_dual_origin.py
# Site A: http://localhost:8090
# Site B: http://localhost:8091
```

## Automated MVP 0.3 Verification

```bash
python3 verify_mvp03.py
```

## License
MIT — see [LICENSE](./LICENSE).
