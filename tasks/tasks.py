from crewai import Task
from agents.researcher import researcher
from agents.writer import writer
from agents.editor import editor
from agents.verifier import verifier
from agents.publisher import publisher

research_task = Task(
    description="""Research the topic: {topic}
    Find latest trends, key points and 
    important information about this topic.""",
    expected_output="""A detailed research summary 
    with key findings, trends and facts about {topic}.""",
    agent=researcher
)

write_task = Task(
    description="""Using the research provided,
    write a complete blog post about {topic}.
    Include proper headings, introduction, 
    main content and conclusion.""",
    expected_output="""A complete well structured 
    blog post about {topic} with headings 
    and engaging content.""",
    agent=writer
)

edit_task = Task(
    description="""Review and improve the blog post.
    Fix grammar, improve clarity and make 
    it more engaging and professional.""",
    expected_output="""An improved polished version 
    of the blog post with better structure 
    and readability.""",
    agent=editor
)

verify_task = Task(
    description="""Fact check the entire blog post.
    Verify all technical claims and facts.
    Flag anything incorrect or outdated.""",
    expected_output="""A verified blog post with 
    all facts confirmed and any corrections made.""",
    agent=verifier
)

publish_task = Task(
    description="""Format the final blog post 
    in proper markdown format and save it 
    as output/blog.md file.""",
    expected_output="""A properly formatted markdown 
    blog post saved as output/blog.md""",
    agent=publisher,
    output_file="output/blog.md"
)