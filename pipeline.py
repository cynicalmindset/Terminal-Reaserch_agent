from agents import search_agetn, read_agent, writer_chain


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # Step 1 - Search
    print("\n" + "=" * 50)
    print("step 1 - search agent is working...")
    print("=" * 50)
    search_agent = search_agetn()
    result = search_agent.invoke(
        {
            "messages": [
                (
                    "user",
                    f"find recent, reliable and detailed information about : {topic}",
                )
            ]
        }
    )
    state["search_results"] = result["messages"][-1].content
    print("\n search_result:", state["search_results"])

    # Step 2 - Reader
    print("\n" + "=" * 50)
    print("Step 2 - Reader agent is now scraping...")
    print("=" * 50)
    reader_agent = read_agent()
    res = reader_agent.invoke(
        {
            "messages": [
                (
                    "user",
                    f"based on the following search result about '{topic}',"
                    f"pick the most relevant URL and scrape it for deeper content.\n\n"
                    f"Search Results:\n{state['search_results'][:800]}",
                )
            ]
        }
    )
    state["scraped_content"] = res["messages"][-1].content
    print("\nscraped_content:\n", state["scraped_content"])

    # Step 3 - Writer
    print("\n" + "=" * 50)
    print("Step 3 - Writer agent is now working...")
    print("=" * 50)
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    state["report"] = writer_chain.invoke(
        {"topic": topic, "research": research_combined}
    )
    print("\n FINAL REPORT:\n", state["report"])
    return state


if __name__ == "__main__":
    topic = input("\nEnter topic: ")
    run_research_pipeline(topic)
