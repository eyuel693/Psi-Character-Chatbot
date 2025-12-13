import os
from utils.logger import get_logger
from prompts.system_prompts import get_system_prompt
from services.psi_engine import default_psi_params, evaluate_ffm_traits

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

logger = get_logger()

_sessions = {}


def get_session_history(session_id: str = "default") -> ChatMessageHistory:
    if session_id not in _sessions:
        _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]


def reset_session(session_id: str = "default") -> ChatMessageHistory:
    _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]


def get_chatbot_response(
    user_input: str,
    chat_history: list | None = None,
    psi_params: dict | None = None,
    session_id: str = "default",
    persona: str = "user"
):
    """
    Generate a chatbot response using:
    - Dorner's Psi Theory (dynamic psychological state)
    - Five-Factor Model (stable personality traits)
    """

    if chat_history is None:
        chat_history = []

    if psi_params is None:
        psi_params = default_psi_params.copy()


    try:
        ffm_traits = evaluate_ffm_traits(psi_params, chat_history)
    except Exception as e:
        logger.warning("FFM evaluation failed, falling back to empty profile: %s", e)
        ffm_traits = {}


    system_prompt = get_system_prompt(
        psi_params=psi_params,
        ffm_traits=ffm_traits,
        persona_name=persona
    )


    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])


    model_name = os.getenv("OLLAMA_MODEL", "llama3")
    llm = ChatOllama(model=model_name)

    chain = prompt | llm

    def _get_session_history(sid: str):
        return get_session_history(sid)

    chain_with_history = RunnableWithMessageHistory(
        runnable=chain,
        get_session_history=_get_session_history,
        input_messages_key="input",
        history_messages_key="history",
    )


    try:
        result = chain_with_history.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}}
        )

        response_text = getattr(result, "content", str(result))

        history_obj = get_session_history(session_id)
        updated_history = []

        for msg in history_obj.messages:
            role = "user" if msg.type == "human" else "assistant"
            updated_history.append({
                "role": role,
                "content": msg.content
            })

        return response_text, updated_history, psi_params

    except Exception as e:
        logger.error("Error in get_chatbot_response: %s", e)
        return f"Error: {str(e)}", chat_history, psi_params
