---
title: WSAL AI Assistant Backend
emoji: 🦯
colorFrom: purple
colorTo: blue
sdk: docker
pinned: false
license: mit
app_port: 7860
---

# 🦯 WSAL — AI Assistant for Visually Impaired

**FastAPI Backend** powering the WSAL mobile application.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/health` | Health check |
| `POST` | `/api/v1/ai/describe-scene` | Scene description |
| `POST` | `/api/v1/ai/detect-objects` | Object detection |
| `POST` | `/api/v1/ai/read-text` | OCR text reading |
| `POST` | `/api/v1/ai/voice-query` | Voice assistant |
| `POST` | `/api/v1/ai/navigation-assist` | Navigation help |
| `POST` | `/api/v1/ai/recognize-face` | Face recognition |

📖 **Full API Docs**: Visit `/docs` endpoint after deployment.
