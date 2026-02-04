from graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    # user_query = "Impact of AI agents in BFSI risk management"
    user_query = "How does Silq integrate commerce, logistics, and financial services for SMEs in emerging markets?"

    result = app.invoke({
        "user_query": user_query,
        "research_notes": [],
        "final_summary": ""
    })

    print("\n===== EXECUTIVE SUMMARY =====\n")
    print(result["final_summary"])
