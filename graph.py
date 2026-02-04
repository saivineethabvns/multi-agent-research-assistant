from langgraph.graph import StateGraph, END
from state import AgentState
from agents.research_agent import research_agent
from agents.summary_agent import summary_agent

def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("research_agent", research_agent)
    workflow.add_node("summary_agent", summary_agent)

    workflow.set_entry_point("research_agent")
    workflow.add_edge("research_agent", "summary_agent")
    workflow.add_edge("summary_agent", END)

    return workflow.compile()
