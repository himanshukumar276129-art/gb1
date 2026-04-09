from flask import Blueprint, request, jsonify
import hashlib
import local_db
import logging
import os

logger = logging.getLogger(__name__)

globle_api = Blueprint('globle_api', __name__)

def verify_api_key():
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return None
    
    api_key = auth_header.split(' ')[1]
    key_hash = hashlib.sha256(api_key.encode()).hexdigest()
    
    user_data = local_db.verify_user_api_key(key_hash)
    return user_data

@globle_api.route('/v1/status', methods=['GET'])
def api_status():
    return jsonify({
        "status": "operational",
        "version": "1.0",
        "model": "globle-1"
    }), 200

@globle_api.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    user_data = verify_api_key()
    if not user_data:
        return jsonify({"error": "Unauthorized"}), 401
    
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    messages = data.get('messages', [])
    if not messages:
        return jsonify({"error": "No messages provided"}), 400
        
    # Extract the last user message as prompt for the current unified system
    prompt = messages[-1].get('content', '')
    
    # We need to call the internal response logic
    # Since we can't easily call the 'ask' function due to its dependency on current_app.root_path etc.
    # We will import the Necessary clients and logic or use a helper from app.py
    
    from app import get_unified_ai_response
    
    email = user_data.get('email', 'api_user')
    is_pro = 'Pro' in str(user_data.get('plan_type', 'Free'))
    
    # Process with the unified system
    response_data = get_unified_ai_response(prompt, email, is_pro)
    
    # Format as OpenAI compatible response
    import time
    return jsonify({
        "id": f"chatcmpl-{int(time.time())}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": data.get('model', 'globle-1'),
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": response_data.get('response', '')
                },
                "finish_reason": "stop"
            }
        ],
        "usage": {
            "prompt_tokens": -1, # Token counting not implemented yet
            "completion_tokens": -1,
            "total_tokens": -1
        }
    }), 200

@globle_api.route('/v1/models', methods=['GET'])
def list_models():
    return jsonify({
        "object": "list",
        "data": [
            {
                "id": "globle-1",
                "object": "model",
                "created": 1704067200,
                "owned_by": "globlexgpt"
            }
        ]
    }), 200
