---
title: India Transition Lab Backend
emoji: 🏭
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# India Transition Lab — Combined Backend

Plain FastAPI backend serving all 5 sector LP/MILP models, run via Dockerfile on
HuggingFace Spaces (CPU Basic, free tier — no GPU/ZeroGPU dependency).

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

## Local dev

```bash
# Individual ports (start_all.ps1)
uvicorn combined_backend:app --port 8000

# HF-style single process
uvicorn app:app --port 7860

# Docker (same as the Space)
docker build -t itl-backend . && docker run -p 7860:7860 itl-backend
```
