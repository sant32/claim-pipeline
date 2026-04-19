# Claim Processing Pipeline (FastAPI + LangGraph)

This project implements a **claim document processing pipeline** using FastAPI and LangGraph. It processes uploaded PDF claims, classifies pages into document types, routes relevant pages to specialized agents, and returns structured JSON output.

---

## Workflow

START → Segregator Agent → (ID Agent, Discharge Summary Agent, Itemized Bill Agent) → Aggregator → END

---

## Segregator Agent

The Segregator Agent uses an LLM to classify each page into:

* claim_forms
* cheque_or_bank_details
* identity_document
* itemized_bill
* discharge_summary
* prescription
* investigation_report
* cash_receipt
* other

It then routes only relevant pages to downstream agents.

---

## Extraction Agents

### ID Agent

* patient_name
* dob
* policy_number

### Discharge Summary Agent

* diagnosis
* admission_date
* discharge_date
* doctor_name

### Itemized Bill Agent

* line items (name, quantity, unit_price, total_price)
* subtotal, tax, discount, total_amount
* validation using calculated totals

---

## API

POST `/api/process`

### Input

* claim_id (string)
* file (PDF)

### Example

curl -X POST "http://127.0.0.1:8000/api/process" 
-F "claim_id=test123" 
-F "file=@final_image_protected.pdf"

---

## Tech Stack

* FastAPI
* LangGraph
* LangChain
* Mistral AI
* Pydantic
* uv (Python package manager)
* Node.js (for auxiliary tooling if applicable)

---

## Project Structure

app/
├── api/routes.py
├── agents/
├── graph/workflow.py
├── schemas/extraction.py
├── services/pdf_parser.py
└── main.py

---

## Run Locally

### 1. Clone Repo

git clone <your-repo-url>
cd <your-project-folder>

---

### 2. Setup Environment (uv)

Install uv (if not installed):
curl -Ls https://astral.sh/uv/install.sh | sh

Create environment and install dependencies:
uv venv
source .venv/bin/activate

Install dependencies:
uv pip install -r requirements.txt

---

### 3. Environment Variables

Create `.env` file:

MISTRAL_API_KEY=your_mistral_api_key

---

### 4. Run Server

uvicorn app.main:app --reload

---

### 5. Swagger Docs

http://127.0.0.1:8000/docs

---

## Notes

* Only relevant pages are routed to each agent (not full PDF)
* Extraction agents work independently (parallel in LangGraph)
* Billing agent includes reconciliation logic (subtotal + tax + total)
* Modular design allows easy extension

---

## Author

Santosh Sakre
