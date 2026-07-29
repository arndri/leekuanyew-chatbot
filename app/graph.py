from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
from app.agents.intent import generate_intent
from app.agents.search import search_documents
from app.agents.retrieve import extract_full_text, build_context
from app.agents.answer import generate_answer
from app.agents.evaluator import evaluate_answer
from app.models import Reference, Evaluation

class GraphState(TypedDict):
    question: str
    intent: str
    topic: str
    search_query: str
    documents: List[Dict[str, Any]]
    context: str
    answer: str
    references: List[Reference]
    evaluation: Evaluation

def intent_node(state: GraphState):
    question = state["question"]
    intent_out = generate_intent(question)
    return {
        "intent": intent_out.intent,
        "topic": intent_out.topic,
        "search_query": intent_out.search_query
    }

def search_node(state: GraphState):
    query = state["search_query"]
    docs = search_documents(query)
    return {"documents": docs}

def extract_node(state: GraphState):
    docs = state["documents"]
    extracted_docs = extract_full_text(docs)
    return {"documents": extracted_docs}

def context_node(state: GraphState):
    docs = state["documents"]
    context_str = build_context(docs)
    return {"context": context_str}

def answer_node(state: GraphState):
    question = state["question"]
    context = state["context"]
    answer = generate_answer(question, context)
    
    # Extract references from docs
    refs = []
    docs = state["documents"]
    seen_urls = set()
    for doc in docs:
        if doc.get("url") and doc["url"] not in seen_urls:
            refs.append(Reference(title=doc.get("title", "Unknown"), url=doc.get("url")))
            seen_urls.add(doc["url"])
            
    return {"answer": answer, "references": refs}

def evaluate_node(state: GraphState):
    question = state["question"]
    context = state["context"]
    answer = state["answer"]
    evaluation = evaluate_answer(question, context, answer)
    return {"evaluation": evaluation}

def create_workflow():
    workflow = StateGraph(GraphState)
    
    workflow.add_node("intent", intent_node)
    workflow.add_node("search", search_node)
    workflow.add_node("extract", extract_node)
    workflow.add_node("context", context_node)
    workflow.add_node("answer", answer_node)
    workflow.add_node("evaluate", evaluate_node)
    
    workflow.set_entry_point("intent")
    
    workflow.add_edge("intent", "search")
    workflow.add_edge("search", "extract")
    workflow.add_edge("extract", "context")
    workflow.add_edge("context", "answer")
    workflow.add_edge("answer", "evaluate")
    workflow.add_edge("evaluate", END)
    
    return workflow.compile()
