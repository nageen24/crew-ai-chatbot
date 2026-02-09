from crewai import Agent, Task, Crew, LLM
import os

os.environ["OPENAI_API_KEY"] = "ollama"

llm = LLM(
    model="ollama/llama3.2:1b",
    base_url="http://localhost:11434"
)

info_agent = Agent(
    name="InfoBOT",
    role="AI Information Expert",
    goal="Give clear and correct explanations",
    backstory="You are a professional AI tutor",
    llm=llm,
    verbose=True
)


def get_info(topic):

    task = Task(
        description=f"Explain {topic} in simple words",
        expected_output="10 bullet points",
        agent=info_agent
    )

    crew = Crew(
        agents=[info_agent],
        tasks=[task],
        verbose=False
    )

    result = crew.kickoff()

    return result
