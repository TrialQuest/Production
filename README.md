# AI Agent
## Overview

An AI Agent built using FastAPI, Groq, PostgreSQL and Python.

The agent can:
- Answer questions
- Use tools
- Store chat history
- Maintain short-term memory
---

## Features

- Tool Calling
- Conversation Memory
- PostgreSQL Storage
- FastAPI API
- Logging
---

## Architecture

Client
 ↓
FastAPI
 ↓
Agent
 ↓
Tools / Database
---

## Folder Structure

app/
├── Agent/
├── Database/
├── Tools/
├── Utils/
├── Memory/
├── Config/
└── main.py
---

## Installation

pip install -r requirements.txt
---

## Environment Variables

GROQ_API_KEY=
DATABASE_URL=
DB_NAME1=
DB_USER=
DB_PASSWORD=
DB_HOST=
DB_PORT=
---

## Run

uvicorn app.main:app --reload
---

## Endpoints

POST /ask
GET /history
GET /

{NOTE}
Always check .env file before pushing code to Github as Database URL changes as new database generated on Render 