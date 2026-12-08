# TriageAI — AI-Powered Customer Support Automation

**Portfolio project | Python · Streamlit · OpenAI API · SQLite · Make-ready workflow**

TriageAI demonstrates how an AI-assisted workflow can reduce repetitive customer-support triage work. It analyzes incoming tickets, recommends a category and priority, detects sentiment, drafts a response, and recommends a team. A human remains responsible for reviewing and sending every response.

## Business problem
Support teams manually read and sort incoming requests. This can create inconsistent categorization, slow routing, and repetitive response drafting.

## Solution
TriageAI provides:
- A simple ticket intake interface
- AI-assisted classification and response drafting
- Priority and sentiment recommendations
- Escalation flags for sensitive or urgent cases
- Team routing recommendations
- SQLite ticket history and a review dashboard
- A deterministic demo mode that works without an API key

## Architecture

```text
Customer ticket
      |
      v
Streamlit intake form
      |
      v
Python validation + triage service
      |
      +------> OpenAI API (optional)
      |             |
      |             v
      |       Structured JSON analysis
      |
      +------> Demo rules (fallback)
                    |
                    v
          Escalation + team recommendation
                    |
                    v
             SQLite ticket store
                    |
                    v
             Human review dashboard
```

## Run locally

1. Install Python 3.10 or newer.
2. Unzip this project and open a terminal in the `triageai_portfolio` folder.
3. Create and activate a virtual environment:

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   streamlit run app.py
   ```

The app opens in your browser. It works in demo mode without an API key.

## Enable live AI analysis (optional)

1. Copy `.env.example` to `.env`.
2. Add your own API key to `OPENAI_API_KEY`.
3. Install/load environment variables in your shell before starting Streamlit. For example, macOS/Linux:
   ```bash
   export $(grep -v '^#' .env | xargs)
   streamlit run app.py
   ```
   Or use your preferred secrets manager. Never commit `.env` or expose an API key in GitHub.
4. The app uses the configured model name in `OPENAI_MODEL`, defaulting to `gpt-4o-mini`.

API usage may incur charges. Keep human review enabled.

## Run tests

```bash
pytest -q
```

## Example test cases

| Ticket | Expected category | Expected handling |
|---|---|---|
| "I was charged twice" | Billing | Billing Support |
| "I cannot log in" | Account Access | Technical Support |
| "Possible fraud on my account" | Trust & Safety | High priority, escalate |
| "Please add CSV export" | Feature Request | Product |

## Make integration extension

This project is ready to be extended with Make:
1. Create a **Custom webhook** trigger in Make.
2. Send a sample ticket payload with `customer`, `email`, `subject`, and `message`.
3. Add an HTTP module to call a deployed API endpoint when you add one to this project.
4. Route based on the returned `priority`, `team`, and `escalate` fields.
5. Send a notification to a support channel or create a ticket in your helpdesk.
6. Require a human approval step before any customer-facing response is sent.

The included app is a working local prototype; the Make webhook/API deployment is an extension task, not a preconfigured live integration.

## Security and responsible AI notes
- Treat ticket contents as untrusted input.
- Do not include passwords, payment card numbers, or sensitive personal information in demo data.
- Do not let AI make refunds, account changes, or send customer messages autonomously.
- Keep a human approval step for customer-facing actions.
- Use environment variables or a secrets manager for API keys.
- Add authentication, rate limiting, input-size limits, logging controls, and privacy review before production deployment.

## Portfolio walkthrough
In a 2–3 minute demo:
1. Submit a duplicate billing charge ticket.
2. Show the category, priority, team and suggested reply.
3. Submit a possible fraud ticket and show the escalation flag.
4. Open the queue and show that the ticket history persists.
5. Explain how Make could route the structured output to a helpdesk after human approval.

## Resume bullet (use after you have run and tested it)
**Built TriageAI, a Python-based AI customer-support triage prototype that classifies incoming tickets, recommends priority and team routing, drafts human-reviewed responses, flags sensitive cases for escalation, and stores ticket history in SQLite.**

Be prepared to explain the design, test cases, limitations, and what you personally implemented.
