def score_sources(results):
    score = 0
    for r in results:
        url = r.get("url", "")

        if ".gov" in url or ".edu" in url:
            score += 3
        elif "news" in url:
            score += 2
        else:
            score += 1

    return score