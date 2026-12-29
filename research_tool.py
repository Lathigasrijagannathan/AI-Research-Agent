import requests


def search_web(query):

    url = "https://api.duckduckgo.com/"

    params = {
        "q": query,
        "format": "json",
        "no_html": 1,
        "skip_disambig": 1
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        results = []

        if data.get("AbstractText"):
            results.append({
                "title": data.get("Heading", "Research Result"),
                "snippet": data["AbstractText"],
                "url": data.get("AbstractURL", "")
            })

        def collect_topics(topics):

            for item in topics:

                if isinstance(item, dict):

                    if "Text" in item:
                        results.append({
                            "title": item["Text"][:80],
                            "snippet": item["Text"],
                            "url": item.get("FirstURL", "")
                        })

                    if "Topics" in item:
                        collect_topics(item["Topics"])

        collect_topics(data.get("RelatedTopics", []))

        return results[:5]

    except requests.RequestException as error:

        print("\nInternet/Search Error:", error)
        return []

    except ValueError:

        print("\nInvalid search response.")
        return []