from flask import Blueprint, request, jsonify, current_app
from services.chatbot_service import get_chatbot_response
from services.psi_engine import calculate_emotions, evaluate_ffm_traits, apply_personality_drift
from utils.logger import get_logger

logger = get_logger()
chat_bp = Blueprint("chat", __name__)

# In-memory personality memory; in production use DB or Redis
_personality_memory = {}

@chat_bp.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json() or {}
    user_input = payload.get("user_input") or payload.get("message")
    chat_history = payload.get("chat_history", [])
    psi_params = payload.get("psi_params")
    session_id = payload.get("session_id", current_app.config.get("SESSION_ID_DEFAULT", "default"))
    persona = payload.get("persona", "user")

    if not user_input or not psi_params:
        logger.warning("Missing parameters in /chat request")
        return jsonify({"error": "user_input and psi_params required"}), 400

    # Retrieve prior personality memory for this session
    ffm_memory = _personality_memory.get(session_id, {})

    # Get response from chatbot
    response_text, updated_history, updated_psi = get_chatbot_response(
        user_input, chat_history, psi_params, session_id=session_id, persona=persona
    )

    # Calculate emotions
    emotions = calculate_emotions(updated_psi)

    # Calculate FFM traits with memory drift
    ffm_traits = evaluate_ffm_traits(updated_psi, updated_history, ffm_memory=ffm_memory)

    # Update personality memory
    _personality_memory[session_id] = apply_personality_drift(ffm_memory, ffm_traits)

    return jsonify({
        "response": response_text,
        "chat_history": updated_history,
        "psi_params": updated_psi,
        "emotions": emotions,
        "ffm_traits": ffm_traits
    }), 200

@chat_bp.route("/update_psi", methods=["POST"])
def update_psi():
    payload = request.get_json() or {}
    psi_params = payload.get("psi_params")
    if not psi_params:
        return jsonify({"error": "psi_params required"}), 400

    # Clamp values 1–10
    for k in psi_params.keys():
        try:
            psi_params[k] = max(1, min(10, int(psi_params[k])))
        except Exception:
            psi_params[k] = 5

    logger.info("PSI updated: %s", psi_params)
    return jsonify({"psi_params": psi_params}), 200
