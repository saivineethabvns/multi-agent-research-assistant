from state import AgentState
from tools.web_search import get_web_search_tool
from guardrails.prompts import RESEARCH_GUARDRAILS
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(
    model="gpt-5-mini",
    temperature=0.2
)

search_tool = get_web_search_tool()

def research_agent(state: AgentState) -> AgentState:
    query = state["user_query"]

    # Step 1: Raw web search
    raw_results = search_tool.invoke(query)

    raw_text = "\n".join(
        [f"{r['title']}: {r['content']}" for r in raw_results]
    )

    # Step 2: Apply guardrails using LLM
    prompt = f"""
    {RESEARCH_GUARDRAILS}

    User Query:
    {query}

    Raw Web Results:
    {raw_text}

    Task:
    - Extract only factual, relevant points
    - Remove speculation or unsafe content
    - Produce concise research notes
    """

    response = llm.invoke(prompt)

    return {
        "research_notes": [response.content]
    }
