import os
from typing import List, Dict, Tuple, Optional
from utils.logger import get_logger
from prompts.system_prompts import get_system_prompt
from services.psi_engine import default_psi_params, evaluate_ffm_traits, apply_personality_drift

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

logger = get_logger()

# In-memory session storage
_sessions: Dict[str, ChatMessageHistory] = {}
_personality_memory: Dict[str, Dict] = {}  # For long-term FFM drift


def get_session_history(session_id: str = "default") -> ChatMessageHistory:
    if session_id not in _sessions:
        _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]


def reset_session(session_id: str = "default") -> ChatMessageHistory:
    _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]


def get_chatbot_response(
    user_input: str,
    chat_history: Optional[List[Dict]] = None,
    psi_params: Optional[Dict] = None,
    session_id: str = "default",
    persona: str = "user"
) -> Tuple[str, List[Dict], Dict]:
    """
    Generate a chatbot response using:
    - Dorner's Psi Theory (dynamic psychological state)
    - Five-Factor Model (stable personality traits with optional memory drift)
    """

    if chat_history is None:
        chat_history = []

    if psi_params is None:
        psi_params = default_psi_params.copy()

    # Retrieve prior personality memory for this session
    ffm_memory = _personality_memory.get(session_id, {})

    # Evaluate FFM traits using current Psi and history
    try:
        ffm_traits = evaluate_ffm_traits(psi_params, chat_history, ffm_memory=ffm_memory)
    except Exception as e:
        logger.warning("FFM evaluation failed, falling back to empty profile: %s", e)
        ffm_traits = {}

    # Update personality memory with drift
    _personality_memory[session_id] = apply_personality_drift(ffm_memory, ffm_traits)

    # Build system prompt
    system_prompt = get_system_prompt(
        psi_params=psi_params,
        ffm_traits=ffm_traits,
        persona_name=persona
    )

    # Create ChatPromptTemplate with history placeholder
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    # Initialize Ollama LLM
    model_name = os.getenv("OLLAMA_MODEL", "llama3")
    llm = ChatOllama(model=model_name)

    # Compose runnable chain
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
        # Invoke chain
        result = chain_with_history.invoke(
            {"input": user_input},
            config={"configurable": {"session_id": session_id}}
        )

        response_text = getattr(result, "content", str(result))

        # Build updated history
        history_obj = get_session_history(session_id)
        updated_history = [
            {"role": "user" if msg.type == "human" else "assistant", "content": msg.content}
            for msg in history_obj.messages
        ]

        return response_text, updated_history, psi_params

    except Exception as e:
        logger.error("Error in get_chatbot_response: %s", e)
        return f"Error: {str(e)}", chat_history, psi_params
