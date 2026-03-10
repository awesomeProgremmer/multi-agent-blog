from crewai import Agent, LLM

# Change this line in all 5 files:
llm = LLM(model="ollama/llama3.1:8b", base_url="http://localhost:11434")

publisher = Agent(
    role="Blog Publisher",
    goal="Format and save the final blog post about {topic} as a markdown file",
    backstory="""You are responsible for final 
    formatting and publishing of blog posts. 
    You ensure the blog is properly formatted 
    in markdown with correct headings, code blocks 
    and structure before saving.""",
    llm=llm,
    verbose=True
)