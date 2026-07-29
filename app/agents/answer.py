from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from app.prompts import LKY_SYSTEM_PROMPT

def generate_answer(question: str, context: str) -> str:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2) # using gpt-4o-mini to save tokens/cost
    
    messages = [
        SystemMessage(content=LKY_SYSTEM_PROMPT),
        HumanMessage(content=f"Context materials:\n{context}\n\nQuestion: {question}")
    ]
    
    response = llm.invoke(messages)
    return response.content
