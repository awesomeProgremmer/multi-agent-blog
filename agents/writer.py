from crewai import Agent, LLM

# Change
llm = LLM(model="ollama/llama3.1:8b", base_url="http://localhost:11434")

writer = Agent(
    role="Tech Blog Writer",
    goal="Write an engaging blog post about {topic}",
    backstory="""You are a skilled tech blog writer with expertise 
    in making complex topics simple and engaging. You write 
    clear structured blogs with proper headings and examples.""",
    llm=llm,
    verbose=True
)