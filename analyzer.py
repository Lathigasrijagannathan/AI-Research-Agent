def analyze_research(results):

    print("\n" + "=" * 55)
    print("          RESEARCH FINDINGS ANALYZER")
    print("=" * 55)

    if not results:
        print("No information available for analysis.")
        return []

    findings = []

    for result in results:

        title = result.get("title", "").strip()
        information = result.get("snippet", "").strip()
        source = result.get("url", "").strip()

        if not information:
            continue

        finding = {
            "title": title,
            "information": information,
            "source": source
        }

        findings.append(finding)

    print("\nTotal findings analyzed:", len(findings))

    for index, finding in enumerate(findings, start=1):

        print(f"\nFinding {index}")
        print("Title:", finding["title"])
        print("Information:", finding["information"])
        print("Source:", finding["source"])

    print("\nResearch analysis completed.")

    return findings