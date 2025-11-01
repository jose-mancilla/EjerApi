from fastapi import APIRouter, Form, UploadFile
from schemas.rag_schemas import InputMessage
from services import rag_service

router = APIRouter()


@router.post("/rag-chat")
async def rag_chat(message:str = Form(...), file: UploadFile = Form(...)):

    content = await file.read()
    text = content.decode("utf-8")

    print("text"+text)
    response = rag_service.get_rag_response(message, text)

    return {"response": response}