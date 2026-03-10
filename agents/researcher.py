from crewai import Agent, LLM
from tools.search_tool import search_tool

# Change this line in all 5 files:
llm = LLM(model="ollama/llama3.1:8b", base_url="http://localhost:11434")

researcher = Agent(
    role="Tech Research Specialist",
    goal="Search for '{topic}' and summarize key findings",
    backstory="""You are an expert tech researcher. 
    When given a topic, search for that exact topic 
    and return a clear detailed summary.""",
    tools=[search_tool],
    llm=llm,
    verbose=True
)