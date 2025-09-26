def simple_fraud_check(job: dict) -> dict:
    # Lightweight heuristics: missing company, extremely short description, suspicious words
    issues = []
    desc = job.get("description","") or ""
    if not job.get("company"):
        issues.append("missing_company")
    if len(desc) < 50:
        issues.append("short_description")
    suspects = ["earn $", "make money fast", "work from home and earn", "no experience required"]
    for s in suspects:
        if s in desc.lower():
            issues.append("spam_phrase")
    return {"fraud_score": len(issues)/3, "issues": issues}
