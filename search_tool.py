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
            timeout=15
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

        for item in data.get("RelatedTopics", []):
            if isinstance(item, dict) and "Text" in item:
                results.append({
                    "title": item.get("Text", "")[:80],
                    "snippet": item.get("Text", ""),
                    "url": item.get("FirstURL", "")
                })

        return results[:5]

    except requests.RequestException as error:
        print("Search error:", error)
        return []

    except ValueError:
        print("Invalid search response.")
        return []