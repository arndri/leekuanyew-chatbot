from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

class IntentOutput(BaseModel):
    intent: str = Field(description="The underlying intent of the user's question.")
    topic: str = Field(description="The main topic of the question.")
    search_query: str = Field(description="An optimized search query to find Lee Kuan Yew's views on the topic.")

def generate_intent(question: str) -> IntentOutput:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    structured_llm = llm.with_structured_output(IntentOutput)
    
    prompt = PromptTemplate(
        template="""Analyze the following user question and generate the intent, topic, and an optimized search query to retrieve relevant speeches, interviews, and materials from Lee Kuan Yew.
        
        Question: {question}""",
        input_variables=["question"]
    )
    
    chain = prompt | structured_llm
    return chain.invoke({"question": question})
