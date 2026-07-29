from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from app.models import Evaluation
from app.prompts import EVALUATOR_SYSTEM_PROMPT
import json

def evaluate_answer(question: str, context: str, answer: str) -> Evaluation:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    # We will use structured output to get the evaluation
    structured_llm = llm.with_structured_output(Evaluation)
    
    prompt = PromptTemplate(
        template="""{system_prompt}
        
        Question: {question}
        
        Context: {context}
        
        Generated Answer: {answer}
        """,
        input_variables=["system_prompt", "question", "context", "answer"]
    )
    
    chain = prompt | structured_llm
    
    try:
        eval_result = chain.invoke({
            "system_prompt": EVALUATOR_SYSTEM_PROMPT,
            "question": question,
            "context": context,
            "answer": answer
        })
        return eval_result
    except Exception as e:
        print(f"Evaluation error: {e}")
        return Evaluation(
            grounded=False,
            hallucination=False,
            style_score=0,
            grounding_score=0,
            overall_score=0,
            feedback=str(e)
        )
