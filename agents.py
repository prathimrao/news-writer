from crewai import Agent,LLM
from tools import tool
from dotenv import load_dotenv
load_dotenv()
#from langchain_google_genai import ChatGoogleGenerativeAI
import os

llm=LLM(model='gemini/model_name',
                            verbose=True,
                            temperature=0.5,
                            google_api_key=os.getenv('GOOGLE_API_KEY'))

news_researcher=Agent(
    role='senior researcher',
    goal='uncover groundbreaking technologies in {topic}',
    verbose=True,
    memory=True,
    backstory=(
        "Driven by curiosity, you're at the forefront of"
        "innovation, eager to explore and share knowledge that could change"
        "the world."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True
)

news_writer=Agent(
    role='writer',
    goal='narrate compelling tech stories about {topic}',
    verbose=True,
    memory=True,
    backstory=(
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner. "
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=False
)