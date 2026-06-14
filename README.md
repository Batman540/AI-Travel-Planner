# AI Travel Planner

An AI-powered travel planning platform built using:

- Next.js
- FastAPI
- PostgreSQL
- Ollama
- Docker (planned)
- AWS deployment (planned)

## Features

- AI itinerary generation
- User authentication
- Trip history storage
- PostgreSQL database
- Local LLM integration

## Tech Stack

Frontend:
- Next.js
- TypeScript
- Tailwind CSS

Backend:
- FastAPI
- SQLAlchemy
- PostgreSQL

AI:
- Ollama
- Phi-3

## Run Locally

Frontend:
npm run dev

Backend:
python -m uvicorn app.main:app --reload

Ollama:
ollama run phi3
