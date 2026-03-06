# Random Tech Networking Platform Backend

## Overview
Production-ready modular monolithic FastAPI backend for a tech networking platform. PostgreSQL, async SQLAlchemy, Alembic, JWT auth, Railway deployment ready.

## Features
- Email/password authentication
- User profiles
- Meetup availability
- Matching lifecycle
- Anonymous identity system
- Friend system

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy 2.0 (async)
- Alembic
- JWT (python-jose)
- Pydantic v2
- Railway ready

## Deployment
- Use `.env.example` for environment variables
- Run with: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

## Project Structure
See `app/` for modular layout.
