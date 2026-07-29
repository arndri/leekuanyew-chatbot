from fastapi import APIRouter, HTTPException
from app.models import UserQuestion, ChatResponse
from app.graph import create_workflow

router = APIRouter()
workflow = create_workflow()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: UserQuestion):
    try:
        inputs = {"question": req.question}
        # Run the workflow
        result = workflow.invoke(inputs)
        
        return ChatResponse(
            answer=result["answer"],
            references=result["references"],
            evaluation=result["evaluation"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
