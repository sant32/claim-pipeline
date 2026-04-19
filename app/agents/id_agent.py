from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from app.schemas.extraction import IDData
from dotenv import load_dotenv

load_dotenv()


llm = ChatMistralAI(model="mistral-large-latest")

PROMPT = ChatPromptTemplate.from_template("""
Extract the following patient identity details:

- patient_name (full name of patient)
- dob (date of birth in any format)
- policy_number (insurance or claim policy number)

Return empty string if not found.

From:
{pages}
""")

chain = PROMPT | llm.with_structured_output(IDData)


def id_agent(state):

    result = chain.invoke({"pages": state["id_pages"]})
    result_dict = result.model_dump()

    return {
        "id_data": result_dict
    }
