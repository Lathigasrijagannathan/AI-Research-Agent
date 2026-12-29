from datetime import datetime
from pathlib import Path


def generate_report(question, results):

    report = []

    report.append("AI RESEARCH AGENT REPORT")
    report.append("=" * 55)

    report.append(f"\nResearch Question: {question}")
    report.append(f"Generated: {datetime.now()}")

    report.append("\n" + "=" * 55)
    report.append("RESEARCH FINDINGS")
    report.append("=" * 55)

    for index, result in enumerate(results, start=1):

        report.append(f"\nResult {index}")
        report.append(f"Title: {result['title']}")
        report.append(f"Information: {result['snippet']}")
        report.append(f"Source: {result['url']}")

    report.append("\n" + "=" * 55)
    report.append("END OF REPORT")

    output_folder = Path("output")
    output_folder.mkdir(exist_ok=True)

    file_path = output_folder / "research_report.txt"

    file_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nResearch report saved successfully!")
    print("Report location:", file_path)