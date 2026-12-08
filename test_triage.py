from triage import _fallback_analysis, analyze_ticket

def test_billing_ticket_is_routed_to_billing():
    result = _fallback_analysis("I was charged twice", "There are two charges on my card.")
    assert result["category"] == "Billing"
    assert result["team"] == "Billing Support"

def test_security_issue_is_escalated():
    result = _fallback_analysis("Possible fraud", "I see a suspicious charge and think this is fraud.")
    assert result["escalate"] is True
    assert result["priority"] == "High"
    assert result["team"] == "Trust & Safety"

def test_demo_mode_returns_required_fields(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    result = analyze_ticket("Feature request", "Please add CSV export.")
    for key in ["category", "priority", "sentiment", "team", "summary", "suggested_reply", "escalate"]:
        assert key in result
