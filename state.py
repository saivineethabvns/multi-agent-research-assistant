from typing import TypedDict, List

class AgentState(TypedDict):
    user_query: str
    research_notes: List[str]
    final_summary: str
