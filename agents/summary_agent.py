from state import AgentState
from guardrails.prompts import SUMMARY_GUARDRAILS
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()


llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2
)

def summary_agent(state: AgentState) -> AgentState:
    notes = "\n".join(state["research_notes"])

    prompt = f"""
    {SUMMARY_GUARDRAILS}

    Research Notes:
    {notes}

    Generate an executive summary.
    """

    response = llm.invoke(prompt)

    return {
        "final_summary": response.content
    }
