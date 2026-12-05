from typing import TypedDict

from langgraph.graph import END, StateGraph

from src.agents.critic import check_answer
from src.config import MAX_CRITIC_RETRIES
from src.language.detect import detect_language
from src.llm.client import ask_llm
from src.memory.short_term import get_history
from src.pipeline import LANGUAGE_NAMES, PROMPT_TEMPLATE, build_context
from src.retrieval.hybrid import hybrid_search


class CopilotState(TypedDict):
    question: str
    session_id: str
    language: str
    hits: list
    draft: str
    issues: list
    retries: int


def intake(state):
    return {"language": detect_language(state["question"]), "retries": 0}


def researcher(state):
    hits = hybrid_search(state["question"])
    history = get_history(state["session_id"]) if state.get("session_id") else []
    history_text = "\n".join(
        f"Q: {turn['question']}\nA: {turn['answer']}" for turn in history
    ) or "(no previous conversation)"
    prompt = PROMPT_TEMPLATE.format(
        context=build_context(hits),
        question=state["question"],
        history=history_text,
        answer_language=LANGUAGE_NAMES[state["language"]],
    )
    if state.get("issues"):
        prompt += "\nFix these problems from your previous draft:\n"
        prompt += "\n".join(f"- {issue}" for issue in state["issues"])
    return {"hits": hits, "draft": ask_llm(prompt)}

def critic(state):
    return {"issues": check_answer(state["draft"], state["hits"])}


def route_after_critic(state):
    if state["issues"] and state["retries"] < MAX_CRITIC_RETRIES:
        return "retry"
    return "done"


def count_retry(state):
    return {"retries": state["retries"] + 1}


def build_graph():
    graph = StateGraph(CopilotState)
    graph.add_node("intake", intake)
    graph.add_node("researcher", researcher)
    graph.add_node("critic", critic)
    graph.add_node("count_retry", count_retry)
    graph.set_entry_point("intake")
    graph.add_edge("intake", "researcher")
    graph.add_edge("researcher", "critic")
    graph.add_conditional_edges(
        "critic", route_after_critic, {"retry": "count_retry", "done": END}
    )
    graph.add_edge("count_retry", "researcher")
    return graph.compile()


APP = build_graph()


def run_graph(question, session_id=None):
    return APP.invoke(
        {
            "question": question,
            "session_id": session_id,
            "language": "en",
            "hits": [],
            "draft": "",
            "issues": [],
            "retries": 0,
        }
    )