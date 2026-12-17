"""Match the scope of a claim to a fictional delivery trial."""

from collections import Counter


def evaluate(deliveries, promised):
    tested = Counter(route for route, _ in deliveries)
    missing = sorted(set(promised) - tested.keys())
    relevant = [hours for route, hours in deliveries if route in promised]
    if not relevant:
        return "HOLD", "no observations"
    late = sum(hours > 48 for hours in relevant)
    if late:
        return "HOLD", f"{late} over 48 hours"
    if missing:
        return "HOLD", "untested route " + ", ".join(missing)
    return "REPORT", f"{len(relevant)}/{len(relevant)} within 48 hours in this trial"


if __name__ == "__main__":
    trial = [("East", 29), ("East", 44), ("West", 51), ("East", 48)]
    for scope in (["East", "West"], ["East", "North"], ["East"]):
        decision, evidence = evaluate(trial, scope)
        print(" + ".join(scope), decision, evidence, sep=" | ")
