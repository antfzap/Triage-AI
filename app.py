import streamlit as st
import pandas as pd
from triage import analyze_ticket, save_ticket, list_tickets, SAMPLE_TICKETS

st.set_page_config(page_title="TriageAI | Support Automation", page_icon="🧭", layout="wide")
st.title("🧭 TriageAI")
st.caption("AI-powered customer support triage · Portfolio demonstration")

with st.sidebar:
    st.subheader("System status")
    st.success("Demo mode ready" if not __import__("os").getenv("OPENAI_API_KEY") else "AI API configured")
    st.caption("AI-generated suggestions require human review. No response is sent automatically.")

tab1, tab2, tab3 = st.tabs(["New ticket", "Ticket queue", "About this project"])

with tab1:
    st.subheader("Submit a support request")
    with st.form("ticket_form"):
        customer = st.text_input("Customer name", "Alex Morgan")
        email = st.text_input("Customer email", "alex@example.com")
        subject = st.text_input("Subject", "I was charged twice")
        message = st.text_area("Describe the issue", "I noticed two charges for the same subscription this morning. Please help me understand what happened.")
        submitted = st.form_submit_button("Analyze and triage", type="primary")
    if submitted:
        if not subject.strip() or not message.strip():
            st.error("Please provide both a subject and a message.")
        else:
            with st.spinner("Analyzing ticket..."):
                result = analyze_ticket(subject, message)
                ticket_id = save_ticket(customer, email, subject, message, result)
            st.success(f"Ticket {ticket_id} analyzed and saved.")
            c1, c2, c3 = st.columns(3)
            c1.metric("Category", result["category"])
            c2.metric("Priority", result["priority"])
            c3.metric("Sentiment", result["sentiment"])
            st.write("**Recommended team:**", result["team"])
            st.write("**AI summary:**", result["summary"])
            st.write("**Suggested response (review before sending):**")
            st.info(result["suggested_reply"])
            if result["escalate"]:
                st.warning("Human review recommended: this ticket meets escalation criteria.")

with tab2:
    st.subheader("Support ticket queue")
    rows = list_tickets()
    if rows:
        df = pd.DataFrame(rows)
        st.dataframe(df[["ticket_id", "created_at", "customer", "subject", "category", "priority", "sentiment", "team", "status"]], use_container_width=True, hide_index=True)
        selected = st.selectbox("Inspect ticket", df["ticket_id"].tolist())
        item = next(x for x in rows if x["ticket_id"] == selected)
        st.markdown(f"**{item['subject']}** — {item['customer']}")
        st.write(item["message"])
        st.write("**Summary:**", item["summary"])
        st.write("**Suggested reply:**")
        st.info(item["suggested_reply"])
        st.caption("Status: Pending human review")
    else:
        st.info("No tickets yet. Submit a request in the New ticket tab.")

with tab3:
    st.subheader("Project overview")
    st.markdown("""
**Business problem:** Support teams spend time manually reading, categorizing, prioritizing and routing incoming tickets.

**Solution:** TriageAI uses an AI-assisted workflow to structure each request, recommend a priority and team, and draft a response for a human agent.

**Core capabilities**
- Ticket intake and validation
- AI-assisted categorization, sentiment and urgency analysis
- Suggested response generation
- Rule-based escalation for high-risk cases
- SQLite ticket history and queue dashboard
- Demo mode that works without an API key

**Responsible automation:** The system never sends messages or makes account changes. A human reviews the suggested response and owns the final decision.
""")
    st.code("streamlit run app.py", language="bash")
    st.write("Try the sample tickets:")
    for sample in SAMPLE_TICKETS:
        with st.expander(sample["subject"]):
            st.write(sample["message"])
