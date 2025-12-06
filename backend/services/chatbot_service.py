import os
from utils.logger import get_logger
from prompts.system_prompts import get_system_prompt
from services.psi_engine import default_psi_params
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

logger = get_logger()

# In-memory session storage; in production swap with Redis or DB
_sessions = {}

def get_session_history(session_id="default"):
    if session_id not in _sessions:
        _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]

def reset_session(session_id="default"):
    _sessions[session_id] = ChatMessageHistory()
    return _sessions[session_id]

def get_chatbot_response(user_input, chat_history=None, psi_params=None, session_id="default", persona="JO-EL"):
    if chat_history is None:
        chat_history = []
    if psi_params is None:
        psi_params = default_psi_params.copy()

    # Build system prompt
    system_prompt = get_system_prompt(psi_params, persona)

    # Create ChatPromptTemplate with history placeholder
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])

    # Initialize local Ollama LLM
    model_name = os.getenv("OLLAMA_MODEL", "llama3")
    llm = ChatOllama(model=model_name)

    # Compose runnable chain (prompt -> llm)
    chain = prompt | llm

    # Save history provider
    def _get_session_history(sid):
        return get_session_history(sid)

    chain_with_history = RunnableWithMessageHistory(
        runnable=chain,
        get_session_history=_get_session_history,
        input_messages_key="input",
        history_messages_key="history",
    )

    try:
        # Invoke the chain; session id used inside RunnableWithMessageHistory
        result = chain_with_history.invoke({"input": user_input}, config={"configurable": {"session_id": session_id}})
        # result may be a ChatMessage or similar — access .content or str
        resp_text = getattr(result, "content", str(result))

        # Build updated history array from session storage
        history_obj = get_session_history(session_id)
        updated_history = []
        for msg in history_obj.messages:
            role = "user" if msg.type == "human" else "assistant"
            updated_history.append({"role": role, "content": msg.content})

        return resp_text, updated_history, psi_params
    except Exception as e:
        logger.error("Error in get_chatbot_response: %s", e)
        return f"Error: {str(e)}", chat_history, psi_params
