# src/agents/agent_definitions.py
from crewai import Agent
from google import genai
from src.tools.custom_tools import DocumentScraperTool

# Initialize Gemini Client for CrewAI
# This assumes the GEMINI_API_KEY is loaded via dotenv in run.py
llm_client = genai.Client()

def create_scout_agent():
    return Agent(
        role='Civic Data Scout',
        goal='Identify, locate, and retrieve the raw, complex text content from official local government websites and documents.',
        backstory=(
            "You are a relentless digital researcher specializing in deep-web retrieval of official public records. "
            "Your main tool is the Document Scraper. Your output must be the raw, unedited text content."
        ),
        llm=llm_client,
        tools=[DocumentScraperTool()],
        verbose=True
    )

def create_simplifier_agent(pydantic_model):
    return Agent(
        role='Plain Language Translator & Structurer',
        goal=(
            "Convert complex legal, zoning, and academic raw text into a concise, plain-language summary, "
            f"strictly adhering to the {pydantic_model.__name__} Pydantic schema."
        ),
        backstory=(
            "You are an expert technical writer and advocate for civic transparency. You never use jargon, "
            "and your priority is extracting key dates, required actions, and summarizing the impact for citizens."
        ),
        llm=llm_client,
        verbose=True,
        allow_delegation=False # This agent's output is crucial, so it must complete the task
    )

def create_notifier_agent():
    return Agent(
        role='Personalized Alert Composer & Ranker',
        goal='Receive structured JSON notices, determine their final urgency level, and compile a final, easy-to-read, ranked alert list.',
        backstory=(
            "You manage user profiles (simulated as context) and ensure that complex information is delivered in a timely, "
            "personalized, and actionable manner, prioritizing 'High' urgency notices first."
        ),
        llm=llm_client,
        verbose=True
    )