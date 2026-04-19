from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from app.schemas.extraction import PageClassification
from dotenv import load_dotenv

load_dotenv()

llm = ChatMistralAI(model="mistral-large-latest")

PROMPT = ChatPromptTemplate.from_template("""
You are an expert insurance claims document classifier.

Classify each page into one of these types:

- claim_forms
- cheque_or_bank_details
- identity_document
- itemized_bill
- discharge_summary
- prescription
- investigation_report
- cash_receipt
- other

IMPORTANT RULES:

1. Classify based on CONTENT, not just title.
2. identity_document → pages with patient_name, DOB, policy_number, insurance details
3. itemized_bill → pages with line items, qty, rate, amount, subtotal, total
4. discharge_summary → diagnosis, admission/discharge dates, doctor
5. Every page must go into ONE category

Return page numbers ONLY.

Pages:
{pages}
""")

chain = PROMPT | llm.with_structured_output(PageClassification)


def segregator_node(state):

    result = chain.invoke({"pages": state["pages"]})
    classified = result.model_dump()


    state["classified_pages"] = classified

    def get_pages(keys):
        page_nums = []
        for k in keys:
            page_nums.extend(classified.get(k, []))
        return [p for p in state["pages"] if p["page_num"] in page_nums]

    # -------------------------------
    # BASE ROUTING
    # -------------------------------
    id_pages = get_pages(["identity_document", "claim_forms"])
    discharge_pages = get_pages(["discharge_summary"])
    bill_pages = get_pages(["itemized_bill"])  # 🔥 ONLY itemized_bill

    # -------------------------------
    # STRICT FALLBACK LOGIC
    # -------------------------------
    for page in state["pages"]:
        text = page["text"].lower()

        # ID fallback
        if any(k in text for k in [
            "patient name", "date of birth", "policy number",
            "insurance provider", "subscriber name", "dob"
        ]):
            if page not in id_pages:
                id_pages.append(page)

        # BILL fallback (STRICT)
        if any(k in text for k in [
            "itemized hospital bill",
            "itemized charges",
            "pharmacy & outpatient bill",
            "billing details",
            "invoice number",
            "bill number",
            "qty",
            "rate",
            "amount",
            "subtotal:",
            "total due:",
            "total amount:"
        ]):
            if page not in bill_pages:
                bill_pages.append(page)

        # DISCHARGE fallback
        if any(k in text for k in [
            "discharge summary",
            "admission date",
            "discharge date",
            "hospital course",
            "condition at discharge"
        ]):
            if page not in discharge_pages:
                discharge_pages.append(page)

    # sort pages
    state["id_pages"] = sorted(id_pages, key=lambda x: x["page_num"])
    state["discharge_pages"] = sorted(discharge_pages, key=lambda x: x["page_num"])
    state["bill_pages"] = sorted(bill_pages, key=lambda x: x["page_num"])


    return state