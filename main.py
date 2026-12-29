from agent.research_agent import run_research
from research.report_generator import generate_report


def main():

    print("=" * 55)
    print("       GENERATIVE AI RESEARCH AGENT")
    print("=" * 55)

    question = input("\nEnter your research question: ")

    if not question.strip():
        print("Please enter a valid research question.")
        return

    results = run_research(question)

    if results:
        generate_report(question, results)


if __name__ == "__main__":
    main()