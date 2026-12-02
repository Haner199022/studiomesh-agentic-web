# Devpost Submission Package — Open Agentic Web Challenge ($10,000)

> **Event**: Open Agentic Web Challenge (Cognizant AI Lab · Mozilla · MIT NANDA · AWS)  
> **Deadline**: January 11, 2027 · 8:00 AM PST  
> **Live Working URL (Site A — Creative Director)**: https://haner199022.github.io/studiomesh-agentic-web/  
> **Live Site A Manifest**: https://haner199022.github.io/studiomesh-agentic-web/site-a-director/agent-manifest.json  
> **Live Site B Peer Page & Manifest**: https://haner199022.github.io/studiomesh-agentic-web/site-b-pricing-peer/ · `agent-manifest.json`  
> **Public Repository**: https://github.com/Haner199022/studiomesh-agentic-web  
> **Demo Video (Local Render)**: `demo-video/exports/studiomesh-demo-16x9.mp4` (**78.5s** · strictly under the 2-minute limit · 1920×1080 30fps)

---

## Project Title
**StudioMesh — Open Agentic Creative Production Web**

## Tagline (Short Description)
A zero-backend, dual-origin Open Agentic Website that orchestrates creative storyboards in the browser and collaborates with external pricing peers under verifiable `sly_data` privacy firewalls.

---

## Inspiration
Creative studios and independent directors use multiple AI tools every day — from brief decoding and shot storyboarding to multi-model video parameter translation and cost estimation. Yet today's AI agents are trapped inside proprietary SaaS silos: users cannot inspect agent instructions, swap inference providers, or let two independent studios' agents collaborate without exposing confidential client budgets or API keys.

We built **StudioMesh** to demonstrate that the **Worldwide Agentic Web (MVP Profile 0.3)** makes portable, auditable, multi-studio agent collaboration possible directly inside an ordinary web browser.

---

## What It Does
StudioMesh splits a commercial video production pipeline across **two independent Open Agentic Websites**:

1. **Site A — Creative Director Studio (`site-a-director/`)**:
   - Publishes a machine-readable `agent-manifest.json` and a resolved, data-only **Neuro SAN JSON network** (`director_orchestrator` + `brief_decoder`, `storyboard_architect`, `compliance_auditor`).
   - Runs a gallery-grade browser runtime with live topology visualization and registered **Site Actions** (`export_production_pack`, `export_sly_data_audit`).
2. **Site B — Peer Video Pipeline & Pricing Site (`site-b-pricing-peer/`)**:
   - An independent CORS-enabled agent origin publishing `production-pricing-peer` (`pipeline_router`, `prompt_translator`, `cost_estimator`).
   - Translates approved storyboards into structured multi-model render parameters and transparent USD cost estimates.
3. **Verifiable Trust Boundary (`sly_data` Firewall + Explicit Consent Gate)**:
   - Before Site A contacts Site B, execution halts at an explicit **Cross-Origin Consent Gate** (failing closed if declined).
   - Once approved, the browser runtime enforces **deny-by-default `sly_data` isolation**: confidential fields (`client_budget_cap`, `visitor_byok_key`, `brand_guidelines`) are visibly redacted while only allowlisted fields (`deliverable_specs`, `aspect_ratio`) cross the origin boundary — rendered live in an inspectable **Outbound Firewall Diff** panel.
4. **Zero-Friction Pluggable Inference & Dual-Mode Deployment**:
   - Works out-of-the-box for judges in a deterministic browser sandbox, while supporting instant **BYOK** routing to any CORS-enabled OpenAI-compatible router (including **Mozilla Otari**, OpenAI, or OpenRouter) stored strictly in tab-local memory.
   - Smart dual-mode peer resolution: automatically targets `http://localhost:8091/agent-manifest.json` during local dual-port testing (`run_dual_origin.py`) and resolves seamlessly over HTTPS (`../site-b-pricing-peer/agent-manifest.json`) on GitHub Pages with zero Mixed-Content blocks.

---

## How We Built It & MVP 0.3 Conformance
- **Portable Data Representation**: Resolved Neuro SAN JSON schemas (`site-a-director/networks/creative-director.json` & `site-b-pricing-peer/networks/production-pricing-peer.json`) with zero server-side includes or hidden prompts.
- **Dual-Origin CORS Deployment**: Verified locally via `run_dual_origin.py` (`localhost:8090` ↔ `localhost:8091`) and end-to-end automated verification `verify_mvp03.py` (cross-origin `Access-Control-Allow-Origin` and `sly_data` policy assertions), plus live HTTPS verification on GitHub Pages.
- **Reusable Open Source Architecture**: Zero build-tool bloat, MIT licensed — deployable to GitHub Pages, Vercel, or Cloudflare Pages in 30 seconds.

---

## 2-Minute Final Submission Steps
1. Upload `demo-video/exports/studiomesh-demo-16x9.mp4` (**78.5s**, strictly `< 2 minutes`) to YouTube as **Public**.
2. Open Devpost (**Open Agentic Web Challenge**), paste:
   - **Live URL**: `https://haner199022.github.io/studiomesh-agentic-web/`
   - **GitHub Repo**: `https://github.com/Haner199022/studiomesh-agentic-web`
   - **YouTube Demo**: *(your uploaded YouTube link)*
3. Copy the write-up sections above and submit before **January 11, 2027 · 8:00 AM PST**.
