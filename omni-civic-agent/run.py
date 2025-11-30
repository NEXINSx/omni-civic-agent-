# run.py
import os
from crewai import Crew, Process, Task
from dotenv import load_dotenv
from google import genai

# --- 1. SETUP ---
# Load environment variables (API Key)
load_dotenv()
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found. Please create a .env file.")

# Import your agent definitions and structured models
from src.tools.pydantic_models import CivicNotice
from src.agents.agent_definitions import create_scout_agent, create_simplifier_agent, create_notifier_agent

# Initialize Agents
ScoutAgent = create_scout_agent()
SimplifierAgent = create_simplifier_agent(CivicNotice)
NotifierAgent = create_notifier_agent()

# --- 2. DEFINE TASKS & FLOW ---
# Mock URLs representing the three target areas. In a real system, these would be discovered.
mock_urls = [
    "https://city.gov/notices/zoning-ordinance-2025-04",
    "https://city.edu/board/agenda-item-7-3-math-curriculum",
    "https://city.gov/alerts/public-health-boil-water-sector-3"
]

# Task A: Retrieval (Scout Agent)
retrieval_tasks = [
    Task(
        description=f"Retrieve the raw text content for the civic notice at: {url}",
        agent=ScoutAgent,
        expected_output=f"The full raw text content of the document located at {url}."
    )
    for url in mock_urls
]

# Task B: Simplification and Structuring (Simplifier Agent)
simplification_task = Task(
    description=(
        "Analyze ALL raw text content from the previous retrieval tasks. "
        "For each document, extract the key dates, required actions, and summarize the impact. "
        "The output MUST be a **list of JSON objects** strictly conforming to the CivicNotice schema."
    ),
    agent=SimplifierAgent,
    context=retrieval_tasks, # Feeds the Scout Agent's output into the Simplifier
    output_json=CivicNotice, # CRUCIAL: Enforces structured output
    expected_output="A list of JSON objects conforming to the CivicNotice schema, containing summaries for all three documents."
)

# Task C: Finalization and Ranking (Notifier Agent)
final_alert_task = Task(
    description=(
        "Review the structured JSON notices. Rank the notices by 'urgency_level' (High, Medium, Low). "
        "Then, generate a FINAL, human-readable summary list of all notices. "
        "The final output should start with the highest urgency notice and must be easy for a citizen to read."
    ),
    agent=NotifierAgent,
    context=[simplification_task],
    expected_output="A single, clear, final list of all processed public notices, ranked by urgency (High first)."
)

# --- 3. EXECUTE THE CREW ---
project_crew = Crew(
    agents=[ScoutAgent, SimplifierAgent, NotifierAgent],
    tasks=retrieval_tasks + [simplification_task, final_alert_task],
    process=Process.sequential, # Defines the critical workflow chain
    verbose=2 # Show step-by-step reasoning for judging
)

print("🚀 Starting the Omni-Civic Agent Crew...")
result = project_crew.kickoff()
print("\n" + "="*50)
print("FINAL OMNI-CIVIC AGENT OUTPUT:")
print("="*50 + "\n")
print(result)