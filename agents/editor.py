from crewai import Agent, LLM

# Change :
llm = LLM(model="ollama/llama3.1:8b", base_url="http://localhost:11434")

editor = Agent(
    role="Senior Content Editor",
    goal="Review and improve the blog post about {topic} for clarity, accuracy and engagement",
    backstory="""You are an experienced content editor 
    with a sharp eye for detail. You improve structure, 
    fix grammar, enhance readability and make sure 
    the blog is professional and engaging.""",
    llm=llm,
    verbose=True
)