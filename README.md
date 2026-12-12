# Daily Brew — Parts A, B and C

## Run locally (Windows PowerShell)
Requires Python 3.10+ and Node 20+.

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env locally with your Groq API key
.venv\Scripts\python seed.py
.venv\Scripts\python -m uvicorn server:app --reload
```
In another terminal:
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. API docs: http://127.0.0.1:8000/docs.

## Evaluation
Run from repository root:
```powershell
.venv\Scripts\python evaluate.py
.venv\Scripts\python grade.py
```
Review every answer against eval/expected.md. Results are saved incrementally; delete both result files before changing model or knowledge base. If rate limited, wait and resume. Set verified model production prices and exchange rate in .env to calculate estimated cost. Free-tier actual spend may be zero; production estimates are separate. Formula: (average input tokens × input USD/million + average output tokens × output USD/million) × 1000 / 1,000,000 × INR/USD. Record pricing source and date. Update this table with actual results after grading.

| Version | Avg input | Avg output | INR / 1000 | Avg latency (s) | Good / 15 |
|---|---:|---:|---:|---:|---:|
| Baseline | Pending | Pending | Pending | Pending | Pending |
| Optimized | Pending | Pending | Pending | Pending | Pending |

BM25 sends at most three entries, reducing prompt size without changing model. Hinglish synonym expansion is deliberately small; evaluate retrieval failures and medical safety. The additional KB entries are fictional policies. No live API results are included.

## Orders
Seed creates 1,000 synthetic orders and three tickets, retaining the original sample rows. The extra shipped_at field is synthetic (including assumed dates for original rows) because creation date is not shipment date. Search resolves the customer then retrieves all their orders newest first. SQLite indexes on order ID, AWB and (phone, created_at) support efficient lookup at 100,000 rows; ticket index supports open-ticket counts. At scale, paginate results and benchmark query plans. Replies are editable and copied, not actually sent. Local demo only; no authentication or real customer data.

## Next week
Add authentication, pagination, retrieval tests for multilingual and adversarial questions, and a real shipping integration. For Dubai, separate market-specific KB entries, currency and delivery policy by locale, and add Arabic retrieval and evaluation.

## Submission checklist
Run live evaluation, grade results, update table, complete genuine AI_NOTES.md, export actual logs, push to GitHub and record a five-minute demo showing results and a real AI mistake you corrected.

## Part A — Product template
Open Products in the sidebar. Both products use the same React component and separate JSON files in `frontend/src/products/`. Edit `offer.json` to change the promotion or its start/end dates (ISO timestamps with IST offset); the banner is visible only within the inclusive window and updates every second. The product packaging is a CSS illustration and reviews are fictional. This is a product section, not a checkout system.

Safe release: preview on a staging store, test both products and offer boundaries (before, during, after), check 375px layout and accessibility, obtain approval, deploy a versioned build and monitor errors. Roll back to the previous build/config if needed. Keep the chatbot's offer knowledge aligned with the active promotion before production deployment.
