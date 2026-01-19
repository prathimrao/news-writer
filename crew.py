from dotenv import load_dotenv
load_dotenv()

from crewai import Crew,Process
from agents import news_researcher,news_writer
from tasks import research_task,write_task

crew=Crew(
    agents=[news_researcher,news_writer],
    tasks=[research_task,write_task],
    process=Process.sequential,
)

result=crew.kickoff(inputs={'topic':'AI in healthcare'})
print(result)