---
title: India Transition Lab Backend
emoji: 🏭
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: "4.44.1"
app_file: app.py
pinned: false
---

# India Transition Lab — Combined Backend

FastAPI backend serving all 5 sector LP/MILP models, wrapped in a minimal Gradio
interface for HuggingFace Spaces (CPU Basic, free tier).

## Sectors

| Sector | Mount | Models |
|--------|-------|--------|
| Steel | `/steel/` | BF-BOF, DRI, EAF, Scrap-EAF |
| Cement | `/cement/` | OPC, Blended, LC3, CCS |
| Aluminium | `/aluminium/` | Primary, Secondary, RE-Smelter |
| Textile | `/textile/` | Coal, Gas, RE, Biomass |
| Fertiliser | `/fertiliser/` | Coal, Gas, Green-H₂, Blue-NH₃ |

## Endpoints

- `GET  /health` — sector mount status
- `GET  /docs` — Swagger UI
- `GET  /{sector}/api/scenarios`
- `GET  /{sector}/api/routes`
- `POST /{sector}/api/run`
- `POST /{sector}/api/lab/run`
- `GET  /ui` — Gradio status page

## Local dev

```bash
# Individual ports (start_all.ps1)
uvicorn combined_backend:app --port 8000

# HF-style single process
uvicorn app:app --port 7860
```
