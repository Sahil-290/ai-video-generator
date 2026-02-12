# AI Video Generator

This is a full-stack AI-powered video generator built using a microservices architecture.

A user enters a topic and number of scenes.  
The system generates a script using an LLM, creates AI images, converts text to speech, composes scene videos, and compiles a final video — all automatically.

The application is containerized using Docker and orchestrated with Docker Compose.

---

# Architecture Overview

The system consists of three services:

1️⃣ Python Service (FastAPI)
- Script generation (LLM)
- Image generation (Hugging Face / fallback)
- Text-to-speech
- Scene video creation (MoviePy)
- Final video compilation


2️⃣ Node Backend (Express)
- Job management system
- Async job handling
- Polling 
- Serves generated videos statically


3️⃣ React Frontend (Vite)
- User input form
- Job submission
- Polling for job status
- Displays final video link



# Request Flow

1. User submits title + scene count from React.
2. React calls Node `/generate`.
3. Node creates a job ID and calls Python service.
4. Python generates the full video pipeline.
5. Node updates job status to `COMPLETED`.
6. React polls `/jobs/:id` until status changes.
7. Final video URL is displayed to the user.


# Docker Setup 

The project uses Docker Compose to run all services together.

# Run the project:

docker compose up --build

# Access Points

Frontend → http://localhost:5173

Node API → http://localhost:4000

Python API Docs → http://localhost:8000/docs


# Folder Structure

ai-video-generator/
│
├── python-service/
│   ├── api.py
│   ├── main.py
│   ├── image_gen.py
│   ├── script_gen.py
│   ├── video_builder.py
│   ├── video_compiler.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── node-backend/
│   ├── index.js
│   ├── package.json
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── Dockerfile (optional)
│
├── docker-compose.yml
└── README.md

# Notes

Videos are stored in a shared Docker volume.

Node serves video files using Express static middleware.

Frontend polls backend until job completion.