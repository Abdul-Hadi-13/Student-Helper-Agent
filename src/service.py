from src import agent as agent_module
from src.guardrails import check_answer, check_question


ERROR_REPLY = "Something went wrong. Please try again."


def get_safe_reply(question: str, config: dict) -> str:
    """Chat: check the question, get the FULL answer, then return it."""
    refusal = check_question(question, agent_module.guard_llm)
    if refusal:
        return refusal

    try:
        # invoke (not stream): nothing is shown until every check has passed
        result = agent_module.agent.invoke(
            {"messages": [{"role": "user", "content": question}]},
            config=config,
        )
    except Exception as error:
        print(f"Chat error: {error}")
        return ERROR_REPLY

    return str(result["messages"][-1].content).strip() or ERROR_REPLY


def run_checked(an_agent, user_text: str, request: str):
    """Planner and quiz: returns (result, None) or (None, message)."""
    refusal = check_question(user_text, agent_module.guard_llm)
    if refusal:
        return None, refusal

    try:
        result = an_agent.invoke(
            {"messages": [{"role": "user", "content": request}]}
        )["structured_response"]
    except Exception as error:
        print(f"Generation error: {error}")
        return None, ERROR_REPLY

    refusal = check_answer(result.model_dump_json(), agent_module.guard_llm)
    return (None, refusal) if refusal else (result, None)


def create_study_plan(topics: list[str], hours: float, extra: str = ""):
    user_text = f"Study topics: {', '.join(topics)}. {extra}"
    request = (
        f"Create a study plan for these topics: {', '.join(topics)}. "
        f"Use {hours} hours per topic. Include one useful tip. {extra}"
    )
    return run_checked(agent_module.planner, user_text, request)


def create_quiz(topic: str):
    request = f"Create one beginner-friendly multiple-choice question about {topic}."
    return run_checked(agent_module.quiz_agent, f"Quiz topic: {topic}", request)
