from tools.search_tool import search_web


def run_research(question):

    print("\n" + "=" * 55)
    print("         AI RESEARCH AGENT")
    print("=" * 55)

    print("\nResearch Question:", question)
    print("\nSelecting Research Tool...")
    print("Searching for relevant information...")

    results = search_web(question)

    if not results:
        print("\nNo research results found.")
        return []

    print("\nResearch Results:")

    for index, result in enumerate(results, start=1):

        print(f"\nResult: {index}")
        print("Title:", result["title"])
        print("Information:", result["snippet"])
        print("Source:", result["url"])

    print("\nResearch collection completed.")

    return results