from crewai import Crew, Process
from agents.researcher import researcher
from agents.writer import writer
from agents.editor import editor
from agents.verifier import verifier
from agents.publisher import publisher
from tasks.tasks import (
    research_task,
    write_task,
    edit_task,
    verify_task,
    publish_task
)
import os
from dotenv import load_dotenv

load_dotenv()

os.makedirs("output", exist_ok=True)

crew = Crew(
    agents=[researcher, writer, editor, verifier, publisher],
    tasks=[research_task, write_task, edit_task, verify_task, publish_task],
    process=Process.sequential,
    verbose=True
)

if __name__ == "__main__":
    topic = input("Enter blog topic: ")
    result = crew.kickoff(inputs={"topic": topic})
    print("\n✅ Blog generated successfully!")
    print("📁 Check output/blog.md file")