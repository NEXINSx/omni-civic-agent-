🥇 Omni-Civic Agent (OCA)
📄 README.md for Omni-Civic Agent (OCA)
Empowering Citizens Through Transparency

Project for: Agents Intensive Capstone Project — Agents for Good Track

The Omni-Civic Agent (OCA) is an advanced multi-agent system built to eliminate information barriers between local governments and citizens.
By autonomously monitoring complex public documents (Zoning Notices, School Board Agendas, Health & Safety Updates), OCA converts dense bureaucratic text into clear, actionable, personalized alerts.

This project directly tackles the problem of civic disengagement caused by the overwhelming complexity and volume of public records.

✨ Key Technical Features (Scoring Focus)

The OCA is engineered to demonstrate mastery of multi-agent orchestration, custom tools, and structured output using the Gemini API and CrewAI.

| Feature                          | Implementation                                                                                                                                   | Competition Relevance                                                          |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| **Multi-Agent Orchestration**    | A 3-agent pipeline (**Scout → Simplifier → Notifier**) runs in a sequential workflow, each responsible for a distinct task.                      | **HIGH** — Meets core requirements for autonomous, collaborative systems.      |
| **Structured Output (Pydantic)** | The **Simplifier Agent** strictly complies with a `CivicNotice` Pydantic schema to ensure clean, reliable JSON for downstream processing.        | **HIGH** — Critical for correctness and agent-to-agent reliability.            |
| **Custom Tool Integration**      | Uses a custom `DocumentScraperTool` to simulate retrieving and cleaning text from complex sources (PDFs, HTML, etc.).                            | **MEDIUM/HIGH** — Provides technical depth beyond simple search tools.         |
| **Memory & Context**             | The **Notifier Agent** applies contextual rules (e.g., *“Always bold key dates”*) to personalize output, simulating persistent user preferences. | **MEDIUM** — Demonstrates applied memory for tailored results.                 |
| **Autonomous Loop**              | Designed to operate continuously on a schedule (mocked using `mock_urls`), ensuring citizens receive timely updates without manual input.        | **HIGH** — Supports the community-focused mission of ongoing civic assistance. |
