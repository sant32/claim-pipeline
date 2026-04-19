from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from app.schemas.extraction import DischargeData
from dotenv import load_dotenv

load_dotenv()


llm = ChatMistralAI(model="mistral-large-latest")

PROMPT = ChatPromptTemplate.from_template("""
Extract:
- diagnosis
- admission_date
- discharge_date
- doctor_name

From:
{pages}
""")

chain = PROMPT | llm.with_structured_output(DischargeData)


def discharge_agent(state):
    result = chain.invoke({"pages": state["discharge_pages"]})
    return {
        "discharge_data": result.model_dump()
    }