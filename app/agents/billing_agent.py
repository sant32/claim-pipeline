from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from app.schemas.extraction import BillingData
from dotenv import load_dotenv

load_dotenv()

llm = ChatMistralAI(model="mistral-large-latest")

PROMPT = ChatPromptTemplate.from_template("""
Extract ALL itemized billing entries.

Each item must include:
- name
- quantity
- unit_price
- total_price

Also extract if available:
- subtotal
- tax
- discount
- total_amount

IMPORTANT:
- Only extract from ITEMIZED BILL sections
- Ignore lab reports, forms, letters
- Do NOT skip rows
- Ensure accuracy

From:
{pages}
""")

chain = PROMPT | llm.with_structured_output(BillingData)


def bill_agent(state):

    result = chain.invoke({"pages": state["bill_pages"]})
    result = result.model_dump()

    items = result.get("items", [])
    subtotal = float(result.get("subtotal", 0) or 0)
    tax = float(result.get("tax", 0) or 0)
    discount = float(result.get("discount", 0) or 0)
    extracted_total = float(result.get("total_amount", 0) or 0)

   
    calculated_total = 0.0
    for item in items:
        try:
            calculated_total += float(item.get("total_price", 0))
        except:
            continue

    calculated_total = round(calculated_total, 2)

   
    if len(state["bill_pages"]) > 1:
        result["note"] = "Billing data extracted from multiple bill-related pages"

   
    is_valid = False

    # Case 1: items sum matches subtotal
    if subtotal > 0 and abs(calculated_total - subtotal) <= 1:
        is_valid = True

    # Case 2: items sum + tax - discount matches total
    elif abs((calculated_total + tax - discount) - extracted_total) <= 1:
        is_valid = True

    if not is_valid and extracted_total > 0:
        result["billing_error"] = {
            "code": "TOTAL_MISMATCH",
            "difference": round(extracted_total - calculated_total, 2),
            "reason": "Calculated line-item total does not reconcile with subtotal/tax/discount/total"
        }

    return {
        "billing_data": result
    }