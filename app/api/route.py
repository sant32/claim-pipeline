from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.pdf_parser import pdf_to_pages
from app.graph.workflow import build_graph

router = APIRouter()
graph = build_graph()


@router.post("/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)
):
    try:
        contents = await file.read()

        pages = pdf_to_pages(contents)

        if not pages:
            raise HTTPException(status_code=400, detail="Failed to extract pages from PDF")

        state = {
            "claim_id": claim_id,
            "pages": pages
        }

        result = graph.invoke(state)

        return result.get("final_output", {})

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))