def ai_analyze(logs):
    patterns = {}

    for log in logs:
        msg = log["message"]
        patterns[msg] = patterns.get(msg, 0) + 1

    insights = []

    for error, count in patterns.items():
        insights.append({
            "error": error,
            "insight": f"Detected {count} occurrences",
            "recommendation": recommend(error)
        })

    return insights

def recommend(error):
    if "Database" in error:
        return "Check DB server and pooling"
    if "Timeout" in error:
        return "Check network and retries"
    return "Review system metrics"
