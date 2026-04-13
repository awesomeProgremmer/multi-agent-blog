from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from crewai import Crew, Process
from agents.researcher import researcher
from agents.writer import writer
from agents.editor import editor
from agents.verifier import verifier
from agents.publisher import publisher
from tasks.tasks import (
    research_task, write_task,
    edit_task, verify_task, publish_task
)
from dotenv import load_dotenv
import os

load_dotenv()
os.makedirs("output", exist_ok=True)

app = FastAPI(title="Multi-Agent Blog API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class BlogRequest(BaseModel):
    topic: str

@app.post("/api/generate")
def generate_blog(req: BlogRequest):
    crew = Crew(
        agents=[researcher, writer, editor, verifier, publisher],
        tasks=[research_task, write_task, edit_task, verify_task, publish_task],
        process=Process.sequential,
        verbose=True
    )
    result = crew.kickoff(inputs={"topic": req.topic})

    return {
        "agents": [
            {"agent": "researcher", "output": str(result.tasks_output[0])},
            {"agent": "writer",     "output": str(result.tasks_output[1])},
            {"agent": "editor",     "output": str(result.tasks_output[2])},
            {"agent": "verifier",   "output": str(result.tasks_output[3])},
            {"agent": "publisher",  "output": str(result.tasks_output[4])},
        ],
        "final_blog": str(result)
    }

