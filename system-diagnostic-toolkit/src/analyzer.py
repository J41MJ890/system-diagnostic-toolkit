from collections import Counter

def analyze_logs(logs):
    errors = [log["message"] for log in logs if log["level"] == "ERROR"]
    total = len(errors)
    counter = Counter(errors)

    results = []

    for error, count in counter.items():
        results.append({
            "error": error,
            "count": count,
            "severity": classify(error, count),
            "score": round((count / total) * 100, 2) if total else 0,
            "suggested_cause": suggest(error)
        })

    return sorted(results, key=lambda x: x["count"], reverse=True)

def classify(error, count):
    if "Database" in error and count >= 3:
        return "HIGH"
    if "Timeout" in error and count >= 2:
        return "MEDIUM"
    return "LOW"

def suggest(error):
    if "Database" in error:
        return "Check DB connections and pool"
    if "Timeout" in error:
        return "Check API latency"
    return "Investigate logs"
