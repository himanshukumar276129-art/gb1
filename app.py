from dotenv import load_dotenv
import os
load_dotenv()

from flask import Flask, render_template, request, jsonify, send_from_directory, redirect, send_file
from flask_cors import CORS
import json
import requests
import io
import hmac
import hashlib
from datetime import datetime, timedelta

try:
    from google.oauth2 import id_token
    from google.auth.transport import requests as google_requests
except Exception as _e:
    print(f"[WARN] google-auth import failed: {_e}")
    id_token = None; google_requests = None

try:
    from gemini_client import GeminiClient
except Exception as _e:
    print(f"[WARN] GeminiClient import failed: {_e}"); GeminiClient = None

try:
    from openrouter_client import OpenRouterClient
except Exception as _e:
    print(f"[WARN] OpenRouterClient import failed: {_e}"); OpenRouterClient = None

try:
    from system_control import SystemControl
except Exception as _e:
    print(f"[WARN] SystemControl import failed: {_e}"); SystemControl = None

try:
    from weather_service import WeatherService
except Exception as _e:
    print(f"[WARN] WeatherService import failed: {_e}"); WeatherService = None

try:
    from news_service import NewsService
except Exception as _e:
    print(f"[WARN] NewsService import failed: {_e}"); NewsService = None

try:
    from imagen_client import ImagenClient
except Exception as _e:
    print(f"[WARN] ImagenClient import failed: {_e}"); ImagenClient = None

try:
    from stability_client import StabilityClient
except Exception as _e:
    print(f"[WARN] StabilityClient import failed: {_e}"); StabilityClient = None

try:
    from crypto_service import CryptoService
except Exception as _e:
    print(f"[WARN] CryptoService import failed: {_e}"); CryptoService = None

try:
    from stock_service import StockService
except Exception as _e:
    print(f"[WARN] StockService import failed: {_e}"); StockService = None

try:
    from runway_client import RunwayClient
except Exception as _e:
    print(f"[WARN] RunwayClient import failed: {_e}"); RunwayClient = None

try:
    from freepik_client import FreepikClient
except Exception as _e:
    print(f"[WARN] FreepikClient import failed: {_e}"); FreepikClient = None

try:
    from huggingface_client import HuggingFaceClient
except Exception as _e:
    print(f"[WARN] HuggingFaceClient import failed: {_e}"); HuggingFaceClient = None

try:
    from veo_client import VeoClient
except Exception as _e:
    print(f"[WARN] VeoClient import failed: {_e}"); VeoClient = None

try:
    from youtube_service import YouTubeService
except Exception as _e:
    print(f"[WARN] YouTubeService import failed: {_e}"); YouTubeService = None

try:
    from kling_client import KlingClient
except Exception as _e:
    print(f"[WARN] KlingClient import failed: {_e}"); KlingClient = None

try:
    from replicate_client import ReplicateClient
except Exception as _e:
    print(f"[WARN] ReplicateClient import failed: {_e}"); ReplicateClient = None

try:
    from image_enhancer import ImageEnhancer
except Exception as _e:
    print(f"[WARN] ImageEnhancer import failed: {_e}"); ImageEnhancer = None

try:
    from tts_service import GlobleTTSService
except Exception as _e:
    print(f"[WARN] GlobleTTSService import failed: {_e}"); GlobleTTSService = None

try:
    from last_tier_generator import LastTierGenerator
except Exception as _e:
    print(f"[WARN] LastTierGenerator import failed: {_e}"); LastTierGenerator = None

try:
    from hindi_tts_service import HindiTTSService
except Exception as _e:
    print(f"[WARN] HindiTTSService import failed: {_e}"); HindiTTSService = None

try:
    from github_client import GitHubClient
except Exception as _e:
    print(f"[WARN] GitHubClient import failed: {_e}"); GitHubClient = None

try:
    from clipdrop_client import ClipDropClient
except Exception as _e:
    print(f"[WARN] ClipDropClient import failed: {_e}"); ClipDropClient = None

try:
    from deepai_client import DeepAIClient
except Exception as _e:
    print(f"[WARN] DeepAIClient import failed: {_e}"); DeepAIClient = None

try:
    from picsart_client import PicsartClient
except Exception as _e:
    print(f"[WARN] PicsartClient import failed: {_e}"); PicsartClient = None

try:
    from picwish_client import PicWishClient
except Exception as _e:
    print(f"[WARN] PicWishClient import failed: {_e}"); PicWishClient = None

try:
    from groq_client import GroqClient
except Exception as _e:
    print(f"[WARN] GroqClient import failed: {_e}"); GroqClient = None

try:
    from comet_client import CometClient
except Exception as _e:
    print(f"[WARN] CometClient import failed: {_e}"); CometClient = None

try:
    from a1_art_client import A1ArtClient
except Exception as _e:
    print(f"[WARN] A1ArtClient import failed: {_e}"); A1ArtClient = None

try:
    from pollinations_client import PollinationsClient
except Exception as _e:
    print(f"[WARN] PollinationsClient import failed: {_e}"); PollinationsClient = None

try:
    from logo_dev_client import LogoDevClient
except Exception as _e:
    print(f"[WARN] LogoDevClient import failed: {_e}"); LogoDevClient = None

try:
    from chutes_client import ChutesClient
except Exception as _e:
    print(f"[WARN] ChutesClient import failed: {_e}"); ChutesClient = None

try:
    from ollama_client import OllamaClient
except Exception as _e:
    print(f"[WARN] OllamaClient import failed: {_e}"); OllamaClient = None

try:
    from bytez_client import BytezClient
except Exception as _e:
    print(f"[WARN] BytezClient import failed: {_e}"); BytezClient = None

try:
    from search_engine_client import search_client
except Exception as _e:
    print(f"[WARN] search_client import failed: {_e}"); search_client = None

try:
    from wikipedia_client import WikipediaClient
except Exception as _e:
    print(f"[WARN] WikipediaClient import failed: {_e}"); WikipediaClient = None

try:
    from nasa_client import NASAClient
except Exception as _e:
    print(f"[WARN] NASAClient import failed: {_e}"); NASAClient = None

try:
    from emoji_service import emoji_service
except Exception as _e:
    print(f"[WARN] emoji_service import failed: {_e}"); emoji_service = None

try:
    from google_sheets_service import sheets_service
except Exception as _e:
    print(f"[WARN] sheets_service import failed: {_e}"); sheets_service = None

try:
    from google_docs_history_service import docs_history_service
except Exception as _e:
    print(f"[WARN] docs_history_service import failed: {_e}"); docs_history_service = None

try:
    from qr_service import qr_service
except Exception as _e:
    print(f"[WARN] qr_service import failed: {_e}"); qr_service = None

try:
    import razorpay
except Exception as _e:
    print(f"[WARN] razorpay import failed: {_e}"); razorpay = None

import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Only add file handler if we're not on Vercel or if we have write access
if not os.environ.get('VERCEL'):
    try:
        file_handler = logging.FileHandler('auth_debug.log')
        file_handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
        logging.getLogger().addHandler(file_handler) 
        logging.getLogger().setLevel(logging.DEBUG)

    except Exception as e:
        print(f"Could not initialize file logging: {e}")

import local_db

# --- STARTUP WRAPPER FOR VERCEL RESILIENCE ---
try:
    logger.info("Starting GlobleXGPT initialization...")
    # Initialize DB on startup
    local_db.init_db()
except Exception as e:
    logger.critical(f"FATAL STARTUP ERROR (DB): {e}")
    print(f"CRITICAL: Database initialization failed: {e}")

app = Flask(__name__)
CORS(app)

@app.after_request
def add_security_headers(response):
    # Fix for Google Login COOP errors
    # 'same-origin-allow-popups' is usually good, but 'unsafe-none' ensures full compatibility
    # with the latest GSI library versions in all environments.
    response.headers['Cross-Origin-Opener-Policy'] = 'unsafe-none'
    response.headers['Referrer-Policy'] = 'no-referrer-when-downgrade'
    return response

@app.errorhandler(500)
def handle_500_error(e):
    logger.error(f"Internal Server Error: {e}")
    return jsonify({"response": "I couldn't get a response. Please try again. 😊✨ 🌟🚀", "emotion": "Sad"}), 500

# Helper for defensive initialization
def safe_init(name, func):
    try:
        return func()
    except Exception as e:
        logger.error(f"[FAIL] {name} initialization failed: {e}")
        print(f"ERROR: {name} init fail: {e}")
        return None

# Load API keys
API_KEY = os.getenv("GEMINI_API_KEY") 
GOOGLE_CLIENT_ID = (os.getenv("GOOGLE_CLIENT_ID") or "").strip()
GOOGLE_CLIENT_SECRET = (os.getenv("GOOGLE_CLIENT_SECRET") or "").strip()
RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")

# Initialize Clients Safely
gemini = safe_init("Gemini", lambda: GeminiClient(API_KEY))
system = safe_init("System", lambda: SystemControl())
weather = safe_init("Weather", lambda: WeatherService(os.getenv("OPENWEATHER_API_KEY")))
news = safe_init("News", lambda: NewsService(os.getenv("NEWS_API_KEY")))
crypto = safe_init("Crypto", lambda: CryptoService(os.getenv("CMC_API_KEY")))
stock = safe_init("Stock", lambda: StockService(os.getenv("ALPHA_VANTAGE_API_KEY")))
youtube = safe_init("YouTube", lambda: YouTubeService(os.getenv("YOUTUBE_API_KEY")))
wikipedia = safe_init("Wikipedia", lambda: WikipediaClient(os.getenv("WIKIPEDIA_URL", "https://www.wikipedia.org/")))
nasa = safe_init("NASA", lambda: NASAClient(os.getenv("NASA_API_KEY"), os.getenv("NASA_BASE_URL", "https://api.nasa.gov/")))

# ClipDrop
clipdrop_keys = [k for k in [os.getenv("CLIPDROP_API_KEY"), os.getenv("CLIPDROP_API_KEY_2"), os.getenv("CLIPDROP_API_KEY_3")] if k]
clipdrop_assistant = safe_init("ClipDrop", lambda: ClipDropClient(clipdrop_keys)) if clipdrop_keys else None

# DeepAI
DEEPAI_API_KEY = os.getenv("DEEPAI_API_KEY")
deepai_assistant = safe_init("DeepAI", lambda: DeepAIClient(DEEPAI_API_KEY)) if DEEPAI_API_KEY else None

# Picsart
picsart_keys = [k for k in [os.getenv("PICSART_API_KEY"), os.getenv("PICSART_API_KEY_2")] if k]
picsart_assistant = safe_init("Picsart", lambda: PicsartClient(picsart_keys)) if picsart_keys else None

# PicWish
PICWISH_API_KEY = os.getenv("PICWISH_API_KEY")
picwish_assistant = safe_init("PicWish", lambda: PicWishClient(PICWISH_API_KEY)) if PICWISH_API_KEY else None

# Initialize A1.art Logo Maker
a1_keys = [k for k in [os.getenv("LOGO_MAKER_API_KEY"), os.getenv("LOGO_MAKER_API_KEY_2"), os.getenv("LOGO_MAKER_API_KEY_3"), os.getenv("LOGO_MAKER_API_KEY_4")] if k]
A1_ART_MODEL = os.getenv("LOGO_MAKER_MODEL") or "A1.art"
a1_art_assistant = safe_init("A1.art", lambda: A1ArtClient(a1_keys, A1_ART_MODEL)) if a1_keys else None

# Initialize Pollinations Assistant
pollinations_keys = [k for k in [os.getenv("POLLINATIONS_API_KEY"), os.getenv("POLLINATIONS_API_KEY_2"), os.getenv("POLLINATIONS_API_KEY_3"), os.getenv("POLLINATIONS_API_KEY_4")] if k]
pollinations_assistant = safe_init("Pollinations", lambda: PollinationsClient(pollinations_keys)) if pollinations_keys else None

# Initialize Logo.dev Assistant
logo_dev_keys = [{"pk": os.getenv(f"LOGO_DEV_PUBLISHABLE_KEY{'_' + str(i) if i > 1 else ''}"), "sk": os.getenv(f"LOGO_DEV_SECRET_KEY{'_' + str(i) if i > 1 else ''}")} for i in range(1, 5)]
logo_dev_keys = [kp for kp in logo_dev_keys if kp.get("pk")]
logo_dev_assistant = safe_init("Logo.dev", lambda: LogoDevClient(logo_dev_keys)) if logo_dev_keys else None

# Usage Limits & Models
FREE_IMAGE_LIMIT = int(os.getenv("FREE_IMAGE_LIMIT", 5))
FREE_VIDEO_LIMIT = int(os.getenv("FREE_VIDEO_LIMIT", 2))
VEO_MODEL = os.getenv("VEO_MODEL", "veo3")

# Razorpay Configuration
razorpay_client = safe_init("Razorpay", lambda: razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))) if RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET else None

# Initialize AI Assistants - 23 Tier Fallback System
ai_tiers = []

# Helper for safe client selection
def get_tier_client(index, fallback=None):
    try:
        if index < len(ai_tiers) and ai_tiers[index]["client"]:
            return ai_tiers[index]["client"]
    except:
        pass
    return fallback or gemini

# --- TIER INITIALIZATION (SPEED PRIORITIZED) ---

# Tier 1, 3, 5, 7: Groq (ULTRA FAST)
for i, suffix, t_num in [(1, "", 1), (3, "_2", 3), (5, "_3", 5), (7, "_4", 7)]:
    key = os.getenv(f"GROQ_API_KEY{suffix}")
    if key: safe_init(f"Tier {t_num}", lambda: ai_tiers.append({"client": GroqClient(key, os.getenv(f"GROQ_MODEL{suffix}")), "name": f"Tier {t_num} (Groq)", "tier": t_num}))

# Tier 2, 4, 6, 8, 9: OpenRouter
for i in range(1, 6):
    key = os.getenv(f"OPENROUTER_API_KEY{'_' + str(i) if i > 1 else ''}")
    model = os.getenv(f"OPENROUTER_MODEL{'_' + str(i) if i > 1 else ''}")
    t_num = [2, 4, 6, 8, 9][i-1]
    if key and "your_api_key" not in key:
        safe_init(f"Tier {t_num}", lambda: ai_tiers.append({"client": OpenRouterClient(key, model), "name": f"Tier {t_num} (OR)", "tier": t_num}))

# Tier 10: Gemini (Reliable Default)
safe_init("Tier 10", lambda: ai_tiers.append({"client": GeminiClient(os.getenv("GEMINI_API_KEY_6") or API_KEY), "name": "Tier 10 (Gemini)", "tier": 10}))

# Tier 11: GitHub
for i, suffix, t_num in [(11, "", 11), (12, "_2", 12), (13, "_3", 13), (14, "_4", 14)]:
    key = os.getenv(f"GITHUB_ACCESS_TOKEN{suffix}")
    if key: safe_init(f"Tier {t_num}", lambda: ai_tiers.append({"client": GitHubClient(key), "name": f"Tier {t_num} (GitHub)", "tier": t_num}))

# Tier 15: Comet
ckey = os.getenv("COMET_API_KEY")
if ckey: safe_init("Tier 15", lambda: ai_tiers.append({"client": CometClient(ckey), "name": "Tier 15 (Comet)", "tier": 15}))

# Tier 16: Chutes
ckey = os.getenv("CHUTES_API_KEY")
if ckey: safe_init("Tier 16", lambda: ai_tiers.append({"client": ChutesClient(ckey, os.getenv("CHUTES_MODEL")), "name": "Tier 16 (Chutes)", "tier": 16}))

# Tier 17: OpenRouter Secondary 
key7 = os.getenv("OPENROUTER_API_KEY_7")
if key7: safe_init("Tier 17", lambda: ai_tiers.append({"client": OpenRouterClient(key7, os.getenv("OPENROUTER_MODEL_7")), "name": "Tier 17 (OR)", "tier": 17}))

# Tier 18-21: Ollama
for i, suffix in [(18, ""), (19, "_2"), (20, "_3"), (21, "_4")]:
    key = os.getenv(f"OLLAMA_API_KEY{suffix}")
    if key: safe_init(f"Tier {i}", lambda: ai_tiers.append({"client": OllamaClient(key, os.getenv("OLLAMA_MODEL")), "name": f"Tier {i} (Ollama)", "tier": i}))

# Tier 22-23: Bytez
for i, suffix in [(22, ""), (23, "_2")]:
    key = os.getenv(f"BYTEZ_API_KEY{suffix}")
    if key: safe_init(f"Tier {i}", lambda: ai_tiers.append({"client": BytezClient(key), "name": f"Tier {i} (Bytez)", "tier": i}))

logger.info(f"Total AI tiers available: {len(ai_tiers)}")
first_ai = get_tier_client(0)
second_ai = get_tier_client(1)
third_ai = get_tier_client(2)

# Media Assistant Assignments
imagen_assistant = safe_init("Imagen", lambda: ImagenClient(os.getenv("IMAGEN_API_KEY"), os.getenv("IMAGEN_MODEL"))) if os.getenv("IMAGEN_API_KEY") else None
stability_assistant = safe_init("Stability", lambda: StabilityClient(os.getenv("STABILITY_API_KEY"), os.getenv("STABILITY_MODEL"))) if os.getenv("STABILITY_API_KEY") else None
kling_assistant = safe_init("Kling Primary", lambda: KlingClient(os.getenv("KLING_ACCESS_KEY"), os.getenv("KLING_SECRET_KEY"))) if os.getenv("KLING_ACCESS_KEY") else None
kling_assistant_2 = safe_init("Kling Tier 2", lambda: KlingClient(os.getenv("KLING_ACCESS_KEY_2"), os.getenv("KLING_SECRET_KEY_2"))) if os.getenv("KLING_ACCESS_KEY_2") else None
kling_assistant_3 = safe_init("Kling Tier 3", lambda: KlingClient(os.getenv("KLING_ACCESS_KEY_3"), os.getenv("KLING_SECRET_KEY_3"))) if os.getenv("KLING_ACCESS_KEY_3") else None
kling_assistant_4 = safe_init("Kling Tier 4", lambda: KlingClient(os.getenv("KLING_ACCESS_KEY_4"), os.getenv("KLING_SECRET_KEY_4"))) if os.getenv("KLING_ACCESS_KEY_4") else None
github_video_assistant = safe_init("GitHub Video", lambda: GitHubClient(os.getenv("GITHUB_ACCESS_TOKEN"))) if os.getenv("GITHUB_ACCESS_TOKEN") else None
github_assistant = github_video_assistant
replicate_assistant = safe_init("Replicate Primary", lambda: ReplicateClient(os.getenv("REPLICATE_API_TOKEN"), os.getenv("REPLICATE_MODEL") or "minimax/video-01")) if os.getenv("REPLICATE_API_TOKEN") else None
replicate_assistant_2 = safe_init("Replicate Tier 2", lambda: ReplicateClient(os.getenv("REPLICATE_API_TOKEN_2"), os.getenv("REPLICATE_MODEL") or "minimax/video-01")) if os.getenv("REPLICATE_API_TOKEN_2") else None
replicate_assistant_3 = safe_init("Replicate Tier 3", lambda: ReplicateClient(os.getenv("REPLICATE_API_TOKEN_3"), os.getenv("REPLICATE_MODEL") or "minimax/video-01")) if os.getenv("REPLICATE_API_TOKEN_3") else None
replicate_assistant_4 = safe_init("Replicate Tier 4", lambda: ReplicateClient(os.getenv("REPLICATE_API_TOKEN_4"), os.getenv("REPLICATE_MODEL") or "minimax/video-01")) if os.getenv("REPLICATE_API_TOKEN_4") else None
runway_assistant = safe_init("Runway", lambda: RunwayClient(os.getenv("RUNWAYML_API_KEY"))) if os.getenv("RUNWAYML_API_KEY") else None
veo_assistant = safe_init("Veo Tier 1", lambda: VeoClient(os.getenv("VEO_API_KEY"), os.getenv("VEO_MODEL") or "veo3")) if os.getenv("VEO_API_KEY") else None
veo_assistant_2 = safe_init("Veo Tier 2", lambda: VeoClient(os.getenv("VEO_API_KEY_2"), os.getenv("VEO_MODEL") or "veo3")) if os.getenv("VEO_API_KEY_2") else None
veo_assistant_3 = safe_init("Veo Tier 3", lambda: VeoClient(os.getenv("VEO_API_KEY_3"), os.getenv("VEO_MODEL") or "veo3")) if os.getenv("VEO_API_KEY_3") else None
veo_assistant_4 = safe_init("Veo Tier 4", lambda: VeoClient(os.getenv("VEO_API_KEY_4"), os.getenv("VEO_MODEL") or "veo3")) if os.getenv("VEO_API_KEY_4") else None
freepik_assistant = safe_init("Freepik Tier 1", lambda: FreepikClient(os.getenv("FREEPIK_API_KEY"))) if os.getenv("FREEPIK_API_KEY") else None
freepik_assistant_2 = safe_init("Freepik Tier 2", lambda: FreepikClient(os.getenv("FREEPIK_API_KEY_2"))) if os.getenv("FREEPIK_API_KEY_2") else None
freepik_assistant_3 = safe_init("Freepik Tier 3", lambda: FreepikClient(os.getenv("FREEPIK_API_KEY_3"))) if os.getenv("FREEPIK_API_KEY_3") else None
freepik_assistant_4 = safe_init("Freepik Tier 4", lambda: FreepikClient(os.getenv("FREEPIK_API_KEY_4"))) if os.getenv("FREEPIK_API_KEY_4") else None
huggingface_assistant = safe_init("HuggingFace", lambda: HuggingFaceClient(os.getenv("HUGGINGFACE_API_KEY"))) if os.getenv("HUGGINGFACE_API_KEY") else None

def get_unified_ai_response(user_input, email, is_pro, file_data=None):
    """
    Unified AI response engine with multi-tier fallback and contextual awareness.
    This is shared between the web chat (/ask) and the external API (/api/v1).
    """
    import time
    start_time = time.time()
    
    # Fast Project Mode Logic
    is_fast_project = "[Project mode]" in user_input
    
    # Context Injection: User Name
    if email != 'guest':
        try:
            current_user_ctx = local_db.get_user_by_email(email)
            if current_user_ctx and current_user_ctx.get('full_name'):
                context_prefix = f"[System Context: The user's name is {current_user_ctx['full_name']}.]\n\n"
                user_input = context_prefix + user_input
        except Exception as e:
            logger.error(f"Context injection error: {e}")

    result = None
    error_keywords = ["API Error", "trouble connecting to my brain", "I'm sorry, I couldn't get a response", "I couldn't get a response", "Rate Limit", "429"]
    
    # Process tiers
    active_tiers = ai_tiers
    if is_fast_project:
        fast_tiers = [t for t in ai_tiers if "Groq" in t["name"]]
        other_tiers = [t for t in ai_tiers if "Groq" not in t["name"]]
        active_tiers = fast_tiers + other_tiers
        logger.info("[OK] Fast Project Mode enabled - Prioritizing Groq Tiers")

    for tier_info in active_tiers:
        tier_name = tier_info["name"]
        tier_client = tier_info["client"]
        
        try:
            logger.info(f"[Processing] Attempting {tier_name}...")
            result = tier_client.get_full_response(user_input, file_data=file_data)
            
            if result and not any(kw in result.get("response", "") for kw in error_keywords):
                logger.info(f"[OK] {tier_name} succeeded!")
                break
            else:
                logger.warning(f"[WARN] {tier_name} returned an error response. Trying next tier...")
                result = None
        except Exception as e:
            logger.error(f"[FAIL] {tier_name} critical failure: {e}")
            result = None
    
    if not result:
        result = {"response": "I couldn't get a response. Please try again. 😊✨ 🌟🚀", "emotion": "Neutral"}
    
    raw_response = result.get("response", "")
    
    # Cleaning Logic
    if isinstance(raw_response, str):
        raw_response = raw_response.strip()
        if (raw_response.startswith("{") or raw_response.startswith('```json\n{')) and '"' in raw_response:
            try:
                temp_resp = raw_response
                if temp_resp.startswith('```json'):
                    temp_resp = temp_resp.replace('```json', '').replace('```', '').strip()
                cleaned_data = json.loads(temp_resp)
                if isinstance(cleaned_data, dict):
                    if "final" in cleaned_data:
                        inner = cleaned_data["final"]
                        raw_response = inner.get("response", str(inner)) if isinstance(inner, dict) else str(inner)
                    elif "response" in cleaned_data:
                        raw_response = cleaned_data.get("response", raw_response)
            except: pass
        
        # Regex cleanup
        import re
        prefixes = [r'^\{"final":\s*\{"response":\s*"', r'^\{"response":\s*"', r'^AI:\s*', r'^Response:\s*']
        for pref in prefixes: raw_response = re.sub(pref, '', raw_response, flags=re.IGNORECASE)
        
        json_garbage_patterns = [
            r'\s*\)?\s*>?\s*```json\s*\{.*\}\s*```\s*$',
            r'\s*\)?\s*>?\s*\{\s*"response"\s*:\s*".*\}\s*$',
            r'[,]?\s*"?\s*emotion\s*"?\s*:\s*"[^"]*"\s*\}*$',
            r'[,]?\s*"?\s*response\s*"?\s*:\s*"[^"]*"\s*\}*$',
            r'"\s*,\s*"[^"]*"\s*:\s*"[^"]*"\s*\}*$',
            r'"\s*\}\s*$', r'\}\s*$'
        ]
        for p in json_garbage_patterns: raw_response = re.sub(p, '', raw_response, flags=re.DOTALL).strip()
        
        if raw_response.startswith('"') and raw_response.endswith('"') and len(raw_response) > 1: raw_response = raw_response[1:-1]
        elif raw_response.startswith('"'): raw_response = raw_response[1:]
        elif raw_response.endswith('"'): raw_response = raw_response[:-1]
        
        while raw_response.startswith('{') or raw_response.endswith('}'):
            if raw_response.startswith('{'): raw_response = raw_response[1:].strip()
            if raw_response.endswith('}'): raw_response = raw_response[:-1].strip()
            if not raw_response: break

        raw_response = raw_response.replace('\\n', '\n').replace('\\"', '"').replace('\\t', '\t').strip()
        if not raw_response: raw_response = "I have processed your request successfully."
    
    # Add Emojis
    final_response = emoji_service.augment_text_with_emojis(raw_response, result.get("emotion", "Neutral"))
    
    # Log History
    try:
        docs_history_service.log_search(email=email, query=user_input, response=final_response)
    except: pass
    
    time_taken = round(time.time() - start_time, 2)
    return {
        "response": final_response,
        "emotion": result.get("emotion", "Neutral"),
        "time_taken": time_taken
    }

@app.route('/health')
def health():
    return jsonify({
        "status": "up",
        "environment": "Vercel" if os.environ.get('VERCEL') else "Local",
        "timestamp": datetime.now().isoformat()
    })

@app.route('/')
def index():
    return render_template('index.html', google_client_id=GOOGLE_CLIENT_ID or "YOUR_GOOGLE_CLIENT_ID", razorpay_key_id=RAZORPAY_KEY_ID)


@app.route('/robots.txt')
def robots():
    return send_from_directory('static', 'robots.txt', mimetype='text/plain')

@app.route('/api-dashboard')
def api_dashboard():
    """Serves the API Dashboard page"""
    return render_template('api_dashboard.html')

@app.route('/api/user/generate_key', methods=['POST'])
def user_generate_key():
    """Generate a new API key for the logged-in user"""
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({"error": "User email required"}), 400
        
    # In a real app, verify session/token here to ensure requester owns the email
    
    # 1. Generate Key
    import secrets
    import hashlib
    new_key = f"globle-{secrets.token_urlsafe(32)}"
    key_hash = hashlib.sha256(new_key.encode()).hexdigest()
    
    # 2. Save to DB
    success = local_db.save_api_key_for_user(email, key_hash)
    
    if success:
        return jsonify({
            "success": True,
            "api_key": new_key
        }), 200
    else:
        return jsonify({"error": "Failed to save API key"}), 500

@app.route('/api/user/key_status', methods=['POST'])
def user_key_status():
    """Check if user has an existing API key"""
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({"error": "Email required"}), 400
        
    has_key = local_db.check_api_key_status(email)
    
    return jsonify({
        "has_key": has_key,
        "message": "Key exists" if has_key else "No key found"
    }), 200

@app.route('/manifest.json')
def manifest():
    return send_from_directory('static', 'manifest.json', mimetype='application/json')

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static', 'img'),
                               'logo.jpg', mimetype='image/jpeg')

@app.route('/download/<platform>')
def download_app(platform):
    """
    Route to handle app downloads for different platforms.
    You can place your app files in static/downloads/ directory
    """
    # Map platforms to file names
    download_files = {
        'android': 'GlobleXGPT.apk',
        'ios': 'GlobleXGPT.ipa',
        'windows': 'GlobleXGPT-Windows-Setup.zip',
        'mac': 'GlobleXGPT.dmg',
        'linux': 'GlobleXGPT.AppImage',
        'web': 'manifest.json'  # For PWA installation
    }
    
    filename = download_files.get(platform)
    if not filename:
        return jsonify({"error": "Platform not supported"}), 404
    
    try:
        # Check if file exists in static/downloads directory
        downloads_dir = os.path.join(app.root_path, 'static', 'downloads')
        if not os.path.exists(downloads_dir):
            os.makedirs(downloads_dir)
        
        file_path = os.path.join(downloads_dir, filename)
        if os.path.exists(file_path):
            return send_from_directory(downloads_dir, filename, as_attachment=True)
        else:
            # Return a message if file doesn't exist yet
            return jsonify({
                "message": f"Download for {platform} is not available yet. Please contact support.",
                "platform": platform
            }), 404
    except Exception as e:
        logger.error(f"Download error: {e}")
        return jsonify({"error": "Download failed"}), 500


@app.route('/signup', methods=['POST'])
def signup():
    """Manual signup with local DB"""
    data = request.json
    email = (data.get('email') or "").strip().lower()
    password = data.get('password')
    full_name = data.get('full_name', '')
    avatar_url = data.get('avatar_url', '')

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user, error = local_db.create_user(email, password, full_name, avatar_url)
    
    if user:
        # Sync registration to Google Sheets
        sheets_service.register_user(
            email=email,
            name=full_name or "User",
            registration_method="Email",
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent', '')
        )
        return jsonify({"message": "Sign up successful", "user": user}), 200
    else:
        return jsonify({"error": error}), 400

@app.route('/login', methods=['POST'])
def login():
    """Manual login with local DB"""
    data = request.json
    email = (data.get('email') or "").strip().lower()
    password = data.get('password')

    user, error = local_db.authenticate_user(email, password)
    
    if user:
        # Sync login
        pro_emails = sheets_service.get_pro_emails()
        is_pro = email in pro_emails
        plan_label = "Pro (Active)" if is_pro else "Free Member"
        
        sheets_service.sync_user(
            email=email,
            name=user.get('full_name', 'N/A'),
            password="LOCAL_HASHED",
            plan_type=f"Login - {plan_label}",
            amount="N/A",
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent', '')
        )

        return jsonify({
            "message": "Login successful",
            "access_token": "local_session_token", # In a real app we'd generate a JWT here
            "user": {
                "id": user['id'],
                "email": user['email'],
                "full_name": user['full_name'],
                "avatar_url": user['avatar_url']
            }
        }), 200
    else:
        return jsonify({"error": error or "Login failed"}), 401

@app.route('/auth/google', methods=['POST'])
def google_auth():
    print("Received Google Auth Request") # Debug
    data = request.json
    token = data.get('credential')
    
    if not token:
        print("Error: No credential token in request")
        return jsonify({"error": "No credential provided"}), 400

    try:
        # Debug: Print first few chars of token
        print(f"Verifying token: {token[:10]}...")
        
        # Create a session with retry logic to handle intermittent SSL/Connection errors
        session = requests.Session()
        retry_strategy = requests.adapters.HTTPAdapter(
            max_retries=3,
            pool_connections=10,
            pool_maxsize=10
        )
        session.mount("https://", retry_strategy)
        session.mount("http://", retry_strategy)
        
        request_adapter = google_requests.Request(session=session)
        
        # Verify the token
        try:
             id_info = id_token.verify_oauth2_token(token, request_adapter, GOOGLE_CLIENT_ID)
        except ValueError as e:
             # Common error: audience mismatch if setup is wrong
             print(f"Token Verification Failed: {e}")
             return jsonify({"error": f"Invalid token: {str(e)}"}), 401
             
        print("Token verified successfully")
        user_id = id_info['sub']
        email = id_info['email'].lower()
        full_name = id_info.get('name', '')
        avatar_url = id_info.get('picture', '')
        
        print(f"User: {email}")
        
        # Save or update user in local database
        local_user, db_error = local_db.get_or_create_google_user(email, full_name, avatar_url)
        if db_error:
            logger.error(f"Local DB Error during Google Auth: {db_error}")

        # Determine current plan status for consistent sheet record
        pro_emails = sheets_service.get_pro_emails()
        # Use local_user's plan type if available, otherwise check sheets
        is_pro = (local_user and 'Pro' in local_user.get('plan_type', 'Free')) or (email in pro_emails)
        plan_label = "Pro (Active)" if is_pro else "Free Member"
        
        # Sync login activity to Google Sheets
        sheets_service.sync_user(
            email=email,
            name=full_name or "N/A",
            password="GOOGLE_OAUTH", # No password for Google Auth
            plan_type=f"Login - {plan_label}",
            amount="N/A",
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent', '')
        )

        return jsonify({
            "message": "Login successful",
            "user": {
                "id": local_user['id'] if local_user else user_id,
                "email": email,
                "full_name": full_name,
                "avatar_url": avatar_url,
                "plan_type": local_user['plan_type'] if local_user else "Free"
            },
            "token": token
        }), 200

    except Exception as e:
        print(f"Login Error (General): {e}")
        logger.error(f"Login Error: {e}")
        return jsonify({"error": str(e)}), 500

# --- GitHub Auth ---
GITHUB_CLIENT_ID = os.getenv("GITHUB_CLIENT_ID")
GITHUB_CLIENT_SECRET = os.getenv("GITHUB_CLIENT_SECRET")

@app.route('/auth/github/login')
def github_login():
    # Explicitly define the redirect_uri to match GitHub App settings
    redirect_uri = "http://localhost:5000/api/auth/github/callback"
    github_auth_url = (
        f"https://github.com/login/oauth/authorize"
        f"?client_id={GITHUB_CLIENT_ID}"
        f"&scope=user:email"
        f"&redirect_uri={redirect_uri}"
    )
    return redirect(github_auth_url)

@app.route('/api/auth/github/callback', strict_slashes=False) # Matches GitHub App setting
@app.route('/auth/github/callback', strict_slashes=False)
@app.route('/auth/callback', strict_slashes=False)
@app.route('/callback', strict_slashes=False)
def github_callback():
    code = request.args.get('code')
    if not code:
        return "Error: No code provided", 400

    # Exchange code for access token
    token_url = "https://github.com/login/oauth/access_token"
    payload = {
        "client_id": GITHUB_CLIENT_ID,
        "client_secret": GITHUB_CLIENT_SECRET,
        "code": code
    }
    headers = {"Accept": "application/json"}
    
    try:
        resp = requests.post(token_url, json=payload, headers=headers)
        data = resp.json()
        access_token = data.get("access_token")
        
        if not access_token:
             return f"Error: Failed to retrieve access token. {data}", 400
             
        # Fetch User Info
        user_resp = requests.get("https://api.github.com/user", headers={
            "Authorization": f"token {access_token}"
        })
        user_data = user_resp.json()
        
        # Fetch Email (if primary is private)
        email_resp = requests.get("https://api.github.com/user/emails", headers={
            "Authorization": f"token {access_token}"
        })
        emails = email_resp.json()
        
        primary_email = None
        for e in emails:
            if isinstance(e, dict) and e.get("primary") and e.get("verified"):
                primary_email = e.get("email")
                break
        if not primary_email and emails and isinstance(emails[0], dict):
             primary_email = emails[0].get("email") # Fallback
             
        email = (primary_email or f"{user_data.get('login')}@github.placeholder").lower()
        full_name = user_data.get('name') or user_data.get('login')
        avatar_url = user_data.get('avatar_url', '')
        user_id = str(user_data.get('id'))
        
        # Sync to Sheets
        pro_emails = sheets_service.get_pro_emails()
        is_pro = email in pro_emails
        plan_label = "Pro (Active)" if is_pro else "Free Member"
        
        sheets_service.sync_user(
            email=email,
            name=full_name,
            password="GITHUB_OAUTH",
            plan_type=f"Login - {plan_label}",
            amount="N/A",
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent', '')
        )
        
        # Render a self-closing script to pass data to frontend
        user_obj_json = json.dumps({
            "id": user_id,
            "email": email,
            "full_name": full_name,
            "avatar_url": avatar_url
        })
        
        html = f"""
        <html>
        <body>
            <p>Login successful! Redirecting...</p>
            <script>
                localStorage.setItem('user', JSON.stringify({user_obj_json}));
                localStorage.setItem('access_token', '{access_token}');
                window.location.href = '/';
            </script>
        </body>
        </html>
        """
        return html

    except Exception as e:
        logger.error(f"GitHub Auth Error: {e}")
        return f"GitHub Login Error: {e}", 500

# Global Promo Code Storage (In-memory for simplicity, can be DB-backed)
ACTIVE_PROMO_CODE = "HIMANSHU2026"
ADMIN_SECRET_CODE = "Abinav_9009" # Should match frontend secret

@app.route('/verify_promo', methods=['POST'])
def verify_promo():
    data = request.json
    code = data.get('code', '').strip()
    email = data.get('email')
    
    if not code or not email:
        return jsonify({"error": "Missing code or email"}), 400
        
    if code.upper() != ACTIVE_PROMO_CODE:
        return jsonify({"error": "Invalid promo code"}), 400
        
    # Apply upgrade
    success, error = local_db.upgrade_user_to_pro(email, 'Pro (Promo)', 30)
    
    if success:
        # Sync to Google Sheets with promo code details
        try:
            user = local_db.get_user_by_email(email)
            user_name = user.get('full_name', 'Unknown') if user else 'Unknown'
            
            sheets_service.log_promo_upgrade(
                email=email,
                name=user_name,
                promo_code=code,
                ip_address=request.remote_addr,
                user_agent=request.headers.get('User-Agent', '')
            )
            logger.info(f"[OK] Promo upgrade synced to Google Sheets for {email}")
        except Exception as e:
            logger.error(f"[FAIL] Failed to sync promo upgrade: {e}")
        
        return jsonify({"message": f"Promo code '{code}' applied successfully! You are now a PRO user.", "success": True}), 200
    else:
        return jsonify({"error": f"Upgrade failed: {error}"}), 500

@app.route('/admin/update_promo', methods=['POST'])
def admin_update_promo():
    global ACTIVE_PROMO_CODE
    data = request.json
    secret = data.get('secret')
    new_code = data.get('new_code')
    
    if secret != ADMIN_SECRET_CODE:
        return jsonify({"error": "Invalid secret code"}), 403
        
    if not new_code or len(new_code) < 3:
        return jsonify({"error": "Invalid new promo code"}), 400
        
    ACTIVE_PROMO_CODE = new_code
    return jsonify({"message": f"Promo code updated to: {new_code}", "success": True}), 200

# ═══════════════════════════════════════════════════════════════════════════
# 💳 RAZORPAY PAYMENT ENDPOINTS
# ═══════════════════════════════════════════════════════════════════════════

@app.route('/create_payment_order', methods=['POST'])
def create_payment_order():
    """Create a Razorpay payment order for PRO plan purchase."""
    if not razorpay_client:
        return jsonify({"error": "Payment gateway not configured"}), 500
    
    try:
        data = request.json
        email = data.get('email', '').strip().lower()
        name = data.get('name', 'User')
        amount = data.get('amount', 9000)  # Default: ₹90 in paise
        
        if not email:
            return jsonify({"error": "Email is required"}), 400
        
        # Create Razorpay order
        receipt_id = f"rcpt_{int(datetime.now().timestamp())}"
        logger.info(f"Creating Razorpay order for {email}, amount: {amount}, receipt: {receipt_id}")
        
        order_data = {
            "amount": amount,  # Amount in paise (₹499 = 49900 paise)
            "currency": "INR",
            "receipt": receipt_id,
            "notes": {
                "email": email,
                "name": name,
                "plan": "PRO",
                "validity": "30 days"
            }
        }
        
        order = razorpay_client.order.create(data=order_data)
        
        logger.info(f"[OK] Payment order created for {email}: {order['id']}")
        
        return jsonify({
            "success": True,
            "order_id": order['id'],
            "amount": order['amount'],
            "currency": order['currency'],
            "key_id": RAZORPAY_KEY_ID
        }), 200
        
    except Exception as e:
        logger.error(f"[FAIL] Payment order creation failed: {e}")
        return jsonify({"error": f"Failed to create payment order: {str(e)}"}), 500

@app.route('/verify_payment', methods=['POST'])
def verify_payment():
    """
    Verify Razorpay payment signature and automatically upgrade user to PRO.
    After successful verification:
    1. Validates payment signature
    2. Upgrades user to PRO in local database (30 days)
    3. Syncs to Google Sheets with payment details
    4. Returns PRO status immediately
    """
    if not razorpay_client:
        return jsonify({"error": "Payment gateway not configured"}), 500
    
    try:
        data = request.json
        payment_id = data.get('razorpay_payment_id')
        order_id = data.get('razorpay_order_id')
        signature = data.get('razorpay_signature')
        email = data.get('email', '').strip().lower()
        name = data.get('name', 'User')
        amount = data.get('amount', 90)  # Amount in rupees
        
        if not all([payment_id, order_id, signature, email]):
            return jsonify({"error": "Missing required payment details"}), 400
        
        # ═══════════════════════════════════════════════════════════════════
        # STEP 1: Verify Payment Signature
        # ═══════════════════════════════════════════════════════════════════
        params_dict = {
            'razorpay_order_id': order_id,
            'razorpay_payment_id': payment_id,
            'razorpay_signature': signature
        }
        
        try:
            # Verify signature using Razorpay SDK
            razorpay_client.utility.verify_payment_signature(params_dict)
            logger.info(f"[OK] Payment signature verified for {email}")
        except Exception as verify_error:
            logger.error(f"[FAIL] Payment signature verification failed: {verify_error}")
            return jsonify({
                "error": "Payment verification failed. Invalid signature.",
                "success": False
            }), 400
        
        # ═══════════════════════════════════════════════════════════════════
        # STEP 2: Upgrade User to PRO in Local Database
        # ═══════════════════════════════════════════════════════════════════
        activation_date = datetime.now()
        expiry_date = activation_date + timedelta(days=30)
        
        success, error = local_db.upgrade_user_to_pro(
            email=email,
            plan_type='Pro (Razorpay)',
            validity_days=30
        )
        
        if not success:
            logger.error(f"[FAIL] Failed to upgrade user {email}: {error}")
            # Continue anyway - payment was successful, we'll retry upgrade
        else:
            logger.info(f"[OK] User {email} upgraded to PRO (30 days)")
        
        # ═══════════════════════════════════════════════════════════════════
        # STEP 3: Sync to Google Sheets with Complete Payment Details
        # ═══════════════════════════════════════════════════════════════════
        try:
            # Get payment method details from Razorpay
            payment_details = data.get('payment_details', 'Credit/Debit Card')
            
            sheets_service.log_payment_success(
                email=email,
                name=name,
                phone=data.get('phone', ''),
                payment_method="Razorpay",
                payment_details=payment_details,
                amount=str(amount),
                transaction_id=payment_id,
                razorpay_order_id=order_id,
                razorpay_payment_id=payment_id,
                promo_code="N/A",
                ip_address=request.remote_addr,
                user_agent=request.headers.get('User-Agent', '')
            )
            logger.info(f"[OK] Payment synced to Google Sheets for {email}")
        except Exception as sheets_error:
            logger.error(f"[FAIL] Failed to sync to Google Sheets: {sheets_error}")
            # Continue - user is already upgraded locally
        
        # ═══════════════════════════════════════════════════════════════════
        # STEP 4: Return Success with PRO Status
        # ═══════════════════════════════════════════════════════════════════
        return jsonify({
            "success": True,
            "message": "Payment successful! You are now a PRO member.",
            "is_pro": True,
            "plan_type": "Pro (Razorpay)",
            "activation_date": activation_date.strftime('%Y-%m-%d'),
            "expiry_date": expiry_date.strftime('%Y-%m-%d'),
            "days_remaining": 30,
            "payment_id": payment_id,
            "order_id": order_id,
            "amount": amount
        }), 200
        
    except Exception as e:
        logger.error(f"[FAIL] Payment verification error: {e}")
        return jsonify({
            "error": f"Payment verification failed: {str(e)}",
            "success": False
        }), 500

@app.route('/update_profile', methods=['POST'])
def update_profile():
    """Update user profile in local DB and sync with sheets."""
    data = request.json
    user_id = data.get('user_id')
    email = data.get('email') # Should ideally be verified via token
    full_name = data.get('full_name')
    avatar_url = data.get('avatar_url')

    if not user_id and not email:
        return jsonify({"error": "User identifier required"}), 400

    updates = {}
    if full_name: updates['full_name'] = full_name
    if avatar_url: updates['avatar_url'] = avatar_url

    if not updates:
        return jsonify({"message": "No changes provided"}), 200

    # 1. Update Local DB
    success = False
    error = None
    
    if user_id:
        success, error = local_db.update_user_profile(user_id, updates)
    
    # Fallback to email if user_id failed or wasn't provided
    if (not success or not user_id) and email:
        user = local_db.get_user_by_email(email)
        if user:
            success, error = local_db.update_user_profile(user['id'], updates)
        elif not user_id: # Only report error if we didn't try user_id or both failed
            return jsonify({"error": "User not found"}), 404

    if not success:
        return jsonify({"error": error or "Update failed"}), 500

    # 2. Sync to Sheets if email is available
    if not email and user_id:
        # We need the email to sync with sheets
        # In this app, the user object usually has it
        pass 

    return jsonify({"message": "Profile updated successfully", "success": True}), 200

@app.route('/check_pro_status', methods=['POST'])
def check_pro_status():
    """
    Checks if a user has PRO status in both local database and Google Sheets.
    """
    data = request.json
    email = (data.get('email') or "").strip().lower()
    
    if not email:
        return jsonify({"is_pro": False}), 200
        
    # 1. Check Local Database (Razorpay/Promo upgrades)
    user_data = local_db.get_user_by_email(email)
    if user_data and 'Pro' in user_data.get('plan_type', 'Free'):
        return jsonify({"is_pro": True, "source": "local"}), 200
        
    # 2. Check Google Sheets (Admin/Manual sheet upgrades)
    try:
        pro_emails = sheets_service.get_pro_emails()
        if email in pro_emails:
            return jsonify({"is_pro": True, "source": "sheets"}), 200
    except Exception as e:
        logger.error(f"Error checking sheets for pro status: {e}")
    
    return jsonify({"is_pro": False}), 200

@app.route('/video_status', methods=['GET'])
def video_status():
    """Diagnostic endpoint to check video AI configuration."""
    status = {
        "Replicate_Primary": "Enabled" if replicate_assistant else "Disabled",
        "Replicate_Secondary": "Enabled" if replicate_assistant_2 else "Disabled",
        "Replicate_Tertiary": "Enabled" if replicate_assistant_3 else "Disabled",
        "Replicate_Quaternary": "Enabled" if replicate_assistant_4 else "Disabled",
        "Kling_AI": "Enabled" if kling_assistant else "Disabled",
        "Kling_AI_Tier_2": "Enabled" if kling_assistant_2 else "Disabled",
        "Kling_AI_Tier_3": "Enabled" if kling_assistant_3 else "Disabled",
        "Kling_AI_Tier_4": "Enabled" if kling_assistant_4 else "Disabled",
        "Veo_Tier_1": "Enabled" if veo_assistant else "Disabled",
        "Veo_Tier_2": "Enabled" if veo_assistant_2 else "Disabled",
        "Veo_Tier_3": "Enabled" if veo_assistant_3 else "Disabled",
        "Veo_Tier_4": "Enabled" if veo_assistant_4 else "Disabled",
        "RunwayML": "Enabled" if runway_assistant else "Disabled",
        "GitHub_Models": "Enabled" if github_assistant else "Disabled",
        "HuggingFace": "Enabled" if huggingface_assistant else "Disabled",
        "VEO_MODEL": VEO_MODEL,
        "Is_PRO_Request": "N/A"
    }
    return jsonify(status), 200

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    if not data:
        return jsonify({"error": "No data provided"}), 400
        
    user_input = data.get('prompt', '')
    if user_input is None:
        user_input = ''
        
    # Get language preference
    language = data.get('lang', 'en')
    if language == 'hi':
        # Append Hindi instruction to prompt if not already there
        if "हिंदी में उत्तर दें" not in user_input:
            user_input = f"{user_input} (कृपया शुद्ध हिंदी में उत्तर दें)"
            
    logger.info(f"Incoming /ask request: prompt='{user_input}', lang='{language}', email='{data.get('email')}'")

    # Safe extraction of email and prompt
    user_email_data = data.get('email')
    if user_email_data is None:
        email = 'guest'
    else:
        email = str(user_email_data).strip().lower()
    
    is_pro = False
    current_images, current_videos = 0, 0
    
    try:
        pro_emails = sheets_service.get_pro_emails() or []
        db_user = local_db.get_user_by_email(email)
        # Check if email is in sheets or if DB plan_type contains "Pro"
        is_pro = email in pro_emails or (db_user and 'Pro' in str(db_user.get('plan_type', 'Free')))
        
        current_images, current_videos = local_db.get_usage(email)
    except Exception as usage_err:
        logger.error(f"Error checking pro/usage status: {usage_err}")
        # Default to safe values if DB/Sheets fail
        is_pro = False 
        current_images, current_videos = 0, 0
    
    # Check for system commands first (conceptual)
    if "screenshot" in user_input.lower():
        system.take_screenshot()
        return jsonify({"response": emoji_service.augment_text_with_emojis("Screenshot taken successfully.", "Neutral"), "emotion": "Neutral"})
    elif "camera" in user_input.lower() or "photo" in user_input.lower():
        system.capture_camera()
        return jsonify({"response": emoji_service.augment_text_with_emojis("Camera image captured.", "Neutral"), "emotion": "Neutral"})
    elif "open" in user_input.lower():
        app_name = user_input.lower().split("open")[-1].strip()
        response_text = system.open_app(app_name)
        return jsonify({"response": emoji_service.augment_text_with_emojis(response_text, "Neutral"), "emotion": "Neutral"})
    elif "weather" in user_input.lower():
        # Enhanced city extraction
        import re
        user_input_low = user_input.lower().strip().strip('?').strip('.')
        city = "London" # Default fallback
        
        # Scenario 1: Look for connecting words (e.g., "weather in Delhi", "weather for Mumbai")
        if " in " in user_input_low:
            city = user_input_low.split(" in ")[-1].strip()
        elif " for " in user_input_low:
            city = user_input_low.split(" for ")[-1].strip()
        elif " at " in user_input_low:
            city = user_input_low.split(" at ")[-1].strip()
        else:
            # Scenario 2: Keyword cleaning (e.g., "Delhi weather details", "Weather Mumbai")
            # Remove noise words to find the city name
            noise_words = ["weather", "details", "info", "report", "today", "check", "now", "current", "temperature", "tell", "me", "the", "about"]
            cleaned_city = user_input_low
            for word in noise_words:
                cleaned_city = re.sub(r'\b' + word + r'\b', '', cleaned_city).strip()
            
            if cleaned_city:
                city = cleaned_city
        
        # Clean up any remaining connecting words at the start
        for word in ["in", "at", "for", "of"]:
            if city.startswith(f"{word} "):
                city = city[len(word)+1:].strip()
                
        weather_info = weather.get_weather(city)
        return jsonify({"response": emoji_service.augment_text_with_emojis(weather_info, "Neutral"), "emotion": "Neutral"})
    elif "news" in user_input.lower():
        news_info = news.get_top_news()
        return jsonify({"response": emoji_service.augment_text_with_emojis(news_info, "Neutral"), "emotion": "Neutral"})
    elif "price of" in user_input.lower() or "price for" in user_input.lower():
        # Try to extract crypto symbol
        words = user_input.lower().split()
        symbol = None
        if "of" in words:
            symbol = words[words.index("of") + 1].strip("?").strip(".")
        elif "for" in words:
            symbol = words[words.index("for") + 1].strip("?").strip(".")
        
        if symbol:
            # Map common names to symbols
            mapping = {"bitcoin": "BTC", "ethereum": "ETH", "solana": "SOL", "dogecoin": "DOGE", "cardano": "ADA"}
            symbol = mapping.get(symbol, symbol)
            
            crypto_info = crypto.get_price(symbol)
            return jsonify({"response": emoji_service.augment_text_with_emojis(crypto_info, "Neutral"), "emotion": "Neutral"})
    elif "crypto" in user_input.lower() or "cryptocurrency" in user_input.lower():
         top_cryptos = crypto.get_top_cryptos()
         return jsonify({"response": emoji_service.augment_text_with_emojis(top_cryptos, "Neutral"), "emotion": "Neutral"})
    elif "stock" in user_input.lower() or "share price" in user_input.lower():
        # Try to extract stock symbol
        words = user_input.lower().split()
        symbol = None
        if "of" in words:
            symbol = words[words.index("of") + 1].strip("?").strip(".")
        elif "for" in words:
            symbol = words[words.index("for") + 1].strip("?").strip(".")
        
        if symbol:
            stock_info = stock.get_stock_price(symbol)
            return jsonify({"response": emoji_service.augment_text_with_emojis(stock_info, "Neutral"), "emotion": "Neutral"})
        else:
            news_info = stock.get_market_news()
            return jsonify({"response": emoji_service.augment_text_with_emojis(news_info, "Neutral"), "emotion": "Neutral"})
    
    elif "youtube" in user_input.lower():
        if "trending" in user_input.lower() or "popular" in user_input.lower():
            trending = youtube.get_trending_videos()
            return jsonify({"response": emoji_service.augment_text_with_emojis(trending, "Happy"), "emotion": "Happy"})
        
        # Extract search query
        query = user_input.lower().replace("youtube", "").replace("search", "").replace("find", "").strip()
        if not query:
            return jsonify({"response": emoji_service.augment_text_with_emojis("What would you like to search for on YouTube?", "Neutral"), "emotion": "Neutral"})
        
        results = youtube.search_videos(query)
        return jsonify({"response": emoji_service.augment_text_with_emojis(results, "Happy"), "emotion": "Happy"})
    
    elif "what is my name" in user_input.lower():
         user_name = "User"
         if email != 'guest':
             try:
                u = local_db.get_user_by_email(email)
                if u and u.get('full_name'):
                    user_name = u['full_name']
             except:
                pass
         
         return jsonify({"response": emoji_service.augment_text_with_emojis(f"Your name is {user_name}.", "Happy"), "emotion": "Happy"})
    
    elif any(kw in user_input.lower() for kw in ["wikipedia", "wekippidea", "wekipedia", "weikedia"]):
         return jsonify({
             "response": f"Here is the link to Wikipedia: {wikipedia.get_link()}",
             "emotion": "Happy"
         })
    
    elif any(kw in user_input.lower() for kw in ["nasa", "space", "astronomy", "apod", "galaxy", "planet"]):
        logger.info(f"[NASA] Space query detected for user {email}")
        apod_data = nasa.get_apod()
        if apod_data:
            response_text = f"### 🌌 {apod_data['title']}\n\n{apod_data['explanation']}\n\n![Astronomy Picture of the Day]({apod_data['url']})"
            return jsonify({
                "response": emoji_service.augment_text_with_emojis(response_text, "Happy"),
                "emotion": "Happy"
            })
        else:
            return jsonify({
                "response": "I'm sorry, I couldn't reach NASA's servers right now. Please try again later.",
                "emotion": "Sad"
            })
    
    # QR Code Generation
    elif any(kw in user_input.lower() for kw in ["generate qr code", "genrate qr code", "create qr code", "make qr code", "qr code for"]):
        # Extract the content for the QR code using a more robust regex
        import re
        # Remove common "generate a qr code for" prefixes
        # This handles optional "a", "an", and connecting words like "for", "of", "with"
        pattern = r'(?i)\b(generate|genrate|create|make|show|give|want|need)\b\s+(a\s+|an\s+)?qr\s+code\s+(for\s+|of\s+|with\s+|to\s+)?'
        qr_content = re.sub(pattern, '', user_input).strip()
        
        # Clean up any leading/trailing punctuation or noise
        qr_content = qr_content.strip(': ').strip()
        
        if not qr_content:
            return jsonify({"response": "Please specify what content (URL or text) you want for the QR code.", "emotion": "Neutral"})
            
        try:
            logger.info(f"[QR] Generating QR code for content: '{qr_content}'")
            qr_image_data = qr_service.generate_qr(qr_content)
            return jsonify({
                "response": f"I've generated a QR code for your request! You can view and download it below. \n\n![QR Code]({qr_image_data})",
                "emotion": "Happy",
                "image_data": qr_image_data
            })
        except Exception as e:
            logger.error(f"QR Generation Error: {e}")
            import traceback
            logger.error(traceback.format_exc())
            return jsonify({"response": f"I'm sorry, I encountered an error while generating your QR code. Detail: {str(e)}", "emotion": "Sad"})
    
    # Image Generation (Consolidated & Fuzzy Detection)
    # This block catches variations including typos like "genrate", "enrate", "genrrate"
    # Enhanced to better detect logo requests and all image-related requests
    is_image_request = False
    
    # Check if it's a logo request (high priority)
    if "logo" in user_input.lower():
        is_image_request = True
        logger.info(f"[Image] Logo request detected for user {email}")
    
    # Check for general image generation keywords
    elif (any(trig in user_input.lower() for trig in ["generate", "genraitve", "genrate", "create", "make", "paint", "draw", "render", "show me", "enrate", "genrrate", "generrate", "design", "imagine", "visualize"]) and \
         any(img_kw in user_input.lower() for img_kw in ["image", "picture", "photo", "art", "illustration", "portrait", "landscape", "sketch", "drawing", "painting", "wallpaper", "avatar", "masterpiece", "cyber", "icon", "graphic"])):
        is_image_request = True
        logger.info(f"[Image] Image generation request detected for user {email}")
    
    # Check for implicit image requests (e.g., "show me a car", "I want a picture of...")
    elif (any(img_kw in user_input.lower() for img_kw in ["image", "picture", "photo", "art", "illustration", "sketch", "painting", "visual"]) and \
          any(action in user_input.lower() for action in ["me", "give", "want", "need", "could you"])):
        is_image_request = True
        logger.info(f"[Image] Implicit image request detected for user {email}")
    
    if is_image_request:
        
        # Sequential Image Fallback System (All Tiers)
        image_assistants = [
            ("Pollinations.ai", pollinations_assistant) if "logo" in user_input.lower() else None,
            ("Logo.dev", logo_dev_assistant) if "logo" in user_input.lower() else None,
            ("A1.art Logo Maker", a1_art_assistant) if "logo" in user_input.lower() else None,
            ("Freepik Tier 1", freepik_assistant),
            ("Freepik Tier 2", freepik_assistant_2),
            ("Freepik Tier 3", freepik_assistant_3),
            ("Freepik Tier 4", freepik_assistant_4),
            ("A1.art (Fallback)", a1_art_assistant),
            ("Hugging Face", huggingface_assistant),
            ("Stability AI", stability_assistant),
            ("Imagen", imagen_assistant),
            ("Last-Tier Failsafe", LastTierGenerator)
        ]
        image_assistants = [a for a in image_assistants if a is not None and a[1] is not None]
        
        # Extract prompt using word boundaries
        import re
        prompt = user_input.lower()
        # Expanded keywords for cleaning, including typos
        keywords = ["generate", "genraitve", "genrate", "create", "make", "paint", "draw", "render", "show", "me", "an", "a", "of", "image", "picture", "photo", "art", "illustration", "portrait", "landscape", "sketch", "drawing", "painting", "wallpaper", "avatar", "enrate", "genrrate", "generrate", "logo", "design", "imagine", "visualize", "could", "you", "please", "give", "want"]
        pattern = r'\b(' + '|'.join(keywords) + r')\b'
        prompt = re.sub(pattern, '', prompt).strip()
        
        logger.info(f"[Image] Cleaned Image Prompt: '{prompt}' for user {email}")

        if not prompt:
             return jsonify({"response": "Please provide a description for the image.", "emotion": "Neutral"})
        
        # Check usage limit
        if not is_pro and current_images >= FREE_IMAGE_LIMIT:
             return jsonify({
                 "response": f"Daily limit reached! Free users can only generate {FREE_IMAGE_LIMIT} images per day. Upgrade to PRO for unlimited generations!",
                 "emotion": "Neutral"
             })
        
        for name, assistant in image_assistants:
            if assistant:
                try:
                    logger.info(f"[Processing] Attempting image generation with {name}...")
                    image_data = assistant.generate_image(prompt)
                    if image_data:
                        logger.info(f"[OK] Image generated with {name}!")
                        local_db.increment_usage(email, 'image')
                        return jsonify({
                            "response": f"I've generated that image for you! ![Generated Image]({image_data})",
                            "emotion": "Happy",
                            "image_data": image_data
                        })
                except Exception as e:
                    logger.error(f"[FAIL] {name} failure: {e}")
        
        return jsonify({"response": "I'm sorry, I couldn't generate that image with any of my available services. Please try a different description.", "emotion": "Sad"})
    
    # Video Generation (Consolidated & Fuzzy Detection)
    elif (any(trig in user_input.lower() for trig in ["generate", "create", "make", "animate", "render", "show me", "genrate", "enrate", "genrrate", "generrate"]) or \
         (any(vid_kw in user_input.lower() for vid_kw in ["video", "clip", "movie", "animation", "motion"]) and \
          any(action in user_input.lower() for action in ["me", "give", "want", "need", "animate"]))) and \
         any(vid_kw in user_input.lower() for vid_kw in ["video", "clip", "movie", "animate", "animation", "motion", "clip"]):
        
        video_assistants = [
            ("Replicate Primary", replicate_assistant),
            ("Replicate Secondary", replicate_assistant_2),
            ("Replicate Tertiary", replicate_assistant_3),
            ("Replicate Quaternary", replicate_assistant_4),
            ("Kling AI", kling_assistant),
            ("Kling AI Tier 2", kling_assistant_2),
            ("Kling AI Tier 3", kling_assistant_3),
            ("Kling AI Tier 4", kling_assistant_4),
            ("RunwayML", runway_assistant),
            ("Veo Tier 1", veo_assistant),
            ("Veo Tier 2", veo_assistant_2),
            ("Veo Tier 3", veo_assistant_3),
            ("Veo Tier 4", veo_assistant_4),
            ("GitHub Models", github_assistant),
            ("Hugging Face", huggingface_assistant),
            ("Last-Tier Failsafe", LastTierGenerator)
        ]
        
        # Extract prompt using word boundaries
        import re
        prompt = user_input.lower()
        # Expanded keywords for cleaning, including typos
        keywords = ["generate", "create", "make", "animate", "render", "show", "me", "a", "an", "of", "video", "clip", "movie", "animation", "motion", "enrate", "genrate", "genrrate", "generrate"]
        pattern = r'\b(' + '|'.join(keywords) + r')\b'
        prompt = re.sub(pattern, '', prompt).strip()
        
        if not prompt:
            prompt = "Animate this image" if data.get('file') else "A cinematic scene"
            
        file_data = data.get('file')
        image_url = None
        if file_data and file_data.get('type', '').startswith('image/'):
            image_url = file_data.get('data')
        
        # Check usage limit
        if not is_pro and current_videos >= FREE_VIDEO_LIMIT:
             return jsonify({
                 "response": f"Daily limit reached! Free users can only generate {FREE_VIDEO_LIMIT} video per day. Upgrade to PRO for unlimited generations!",
                 "emotion": "Neutral"
             })

        errors = []
        for name, assistant in video_assistants:
            if assistant:
                try:
                    logger.info(f"[Processing] Attempting video generation with {name} for prompt: {prompt}")
                    video_url = assistant.generate_video(prompt, image_url=image_url)
                    if video_url:
                        logger.info(f"[OK] Video generated with {name}!")
                        local_db.increment_usage(email, 'video')
                        return jsonify({
                            "response": f"I've generated that video for you! \n\n<video controls width='100%' style='border-radius:10px; margin-top:10px;'><source src='{video_url}' type='video/mp4'>Your browser does not support the video tag.</video>",
                            "emotion": "Happy",
                            "video_url": video_url
                        })
                    else:
                        errors.append(f"{name}: Returned no URL")
                        logger.warning(f"[WARN]️ {name} returned None (no video URL)")
                except Exception as e:
                    import traceback
                    error_trace = traceback.format_exc()
                    # Capture the actual error message
                    error_msg_short = str(e).split('\n')[0]
                    errors.append(f"{name}: {error_msg_short}")
                    logger.error(f"[FAIL] {name} failure: {e}")
        
        # Video Idea Generator
        video_ideas = [
            "A futuristic city with flying neon cars and rain-soaked streets",
            "A majestic dragon flying over a snow-capped mountain range",
            "A tiny robot exploring a giant kitchen, looking curious",
            "A peaceful underwater coral reef with glowing jellyfish",
            "A cinematic sunrise over a calm forest lake with morning mist"
        ]
        import random
        suggested_idea = random.choice(video_ideas)

        # Enhanced error message with troubleshooting info
        error_msg = (
            "I'm sorry, I couldn't generate that video. All available services returned an error.\n\n"
            "🔍 **Diagnostics:**\n"
            + "\n".join([f"• {err}" for err in errors[:10]]) + "\n\n"
            "💡 **Video Idea for you:**\n"
            f"Try this prompt: *\"{suggested_idea}\"* - it's designed to work well with video AI!\n\n"
            "🛠️ **Troubleshooting:**\n"
            "• Check if your API keys in .env are valid\n"
            "• Ensure you haven't run out of credits on Veo/Runway\n"
            "• Simplify your prompt for better success rate\n\n"
        )
        
        if not is_pro:
            error_msg += "⭐ **PRO Users** get priority access and higher reliability. Upgrade now to unlock premium video AI!"
        
        logger.error(f"[FAIL] All video services failed for prompt: {prompt}")
        return jsonify({"response": error_msg, "emotion": "Sad"})
    
    # Web Search Capability (Fuzzy Trigger)
    search_keywords = ["search", "find", "who is", "what is", "about", "latest", "news", "price", "stock", "weather"]
    if any(kw in user_input.lower() for kw in search_keywords) and len(user_input.split()) < 20: 
        # Only search if it looks like a lookup, not a long conversation
        # We can also explicitly check for "search" or "look up"
        if "search" in user_input.lower() or "look up" in user_input.lower() or "find information" in user_input.lower():
             logger.info(f"[Web] Triggering Web Search for: {user_input}")
             search_results = search_client.search(user_input)
             user_input = f"{user_input}\n\n[CONTEXT FROM WEB SEARCH]:\n{search_results}"



    # Call Unified AI Engine

    # Redirecting to Unified Engine...
    
    
    response_data = get_unified_ai_response(user_input, email, is_pro, file_data=data.get('file'))
    return jsonify(response_data)
    


@app.route('/enhance_image', methods=['POST'])
def enhance_image():
    """
    Enhance (upscale) an image using ClipDrop, DeepAI, Picsart, or PicWish fallback.
    """
    if not clipdrop_assistant and not deepai_assistant and not picsart_assistant and not picwish_assistant:
        return jsonify({"error": "No image enhancement service configured"}), 500
        
    try:
        data = request.json
        image_data = data.get('image')
        target_width = data.get('target_width', 2048)
        target_height = data.get('target_height', 2048)
        
        if not image_data:
            return jsonify({"error": "No image data provided"}), 400
            
        enhanced_image = None
        
        # Try ClipDrop first
        if clipdrop_assistant:
            logger.info("[Image] Enhancing image via ClipDrop...")
            enhanced_image = clipdrop_assistant.upscale_image(image_data, target_width, target_height)
        
        # If ClipDrop failed, try DeepAI
        if not enhanced_image and deepai_assistant:
            logger.info("[Image] ClipDrop failed or unavailable, trying DeepAI...")
            enhanced_image = deepai_assistant.upscale_image(image_data)
            
        # If both failed, try Picsart
        if not enhanced_image and picsart_assistant:
            logger.info("[Image] Previous services failed, trying Picsart...")
            enhanced_image = picsart_assistant.upscale_image(image_data)

        # If all failed, try PicWish
        if not enhanced_image and picwish_assistant:
            logger.info(f"[Image] Previous services failed, trying PicWish...")
            enhanced_image = picwish_assistant.upscale_image(image_data)
            
        # Final Fallback: Local Image Enhancer (OpenCV/Pillow)
        if not enhanced_image:
            logger.info("[Image] All external services failed, using Local AI Enhancer...")
            try:
                enhanced_image = ImageEnhancer.enhance_base64_image(image_data)
            except Exception as le:
                logger.error(f"[FAIL] Local Enhancer failed: {le}")
        
        if enhanced_image:
            return jsonify({
                "success": True,
                "enhanced_image": enhanced_image
            }), 200
        else:
            return jsonify({"error": "Failed to enhance image with all available services"}), 500
            
    except Exception as e:
        logger.error(f"Enhance image error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/tts', methods=['POST'])
def tts():
    """
    Generate speech from text using GlobleTTSService.
    """
    if not GlobleTTSService:
        return jsonify({"error": "TTS service not configured"}), 500
    try:
        data = request.json
        text, voice, lang = data.get('text', ''), data.get('voice'), data.get('lang', 'en')
        if not text: return jsonify({"error": "No text provided"}), 400
        
        audio = None
        if lang == 'hi' and HindiTTSService:
            # Use specialized Hindi service
            audio = HindiTTSService.generate_hindi_speech_base64(text)
        elif GlobleTTSService:
            # Use general service
            audio = GlobleTTSService.generate_speech_base64(text, lang=lang, voice=voice)
            
        if audio: return jsonify({"success": True, "audio": audio}), 200
        return jsonify({"error": "Failed to generate speech"}), 500
    except Exception as e:
        logger.error(f"TTS error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/submit_payment', methods=['POST'])

def submit_payment():
    """
    Handle payment submission - collects user details and payment screenshot,
    then sends an email notification to heyhkhimanshu@gmail.com
    """
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        name = data.get('name', '').strip()
        phone = data.get('phone', '').strip()
        email = data.get('email', '').strip().lower()
        screenshot = data.get('screenshot', '')
        amount = data.get('amount', '₹90')
        timestamp = data.get('timestamp', '')
        
        # Validation
        if not name or not phone or not email:
            return jsonify({"error": "Missing required fields"}), 400
        
        if not screenshot:
            return jsonify({"error": "Payment screenshot is required"}), 400
        
        # Email validation
        import re
        email_regex = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
        if not re.match(email_regex, email):
            return jsonify({"error": "Invalid email format"}), 400
        
        # Send email notification
        try:
            import smtplib
            from email.mime.multipart import MIMEMultipart
            from email.mime.text import MIMEText
            from email.mime.base import MIMEBase
            from email import encoders
            import base64
            from datetime import datetime
            
            # Email configuration
            sender_email = os.getenv("SMTP_EMAIL", "noreply@globleXgpt.com")
            sender_password = os.getenv("SMTP_PASSWORD", "")
            receiver_email = "heyhkhimanshu@gmail.com"
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = receiver_email
            msg['Subject'] = f"🎉 New Pro Plan Payment - {name}"
            
            # Email body
            body = f"""
<html>
<body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
    <div style="max-width: 600px; margin: 0 auto; padding: 20px; background-color: #f9f9f9; border-radius: 10px;">
        <h2 style="color: #FFD700; text-align: center;">💰 New Pro Plan Payment Received!</h2>
        
        <div style="background: white; padding: 20px; border-radius: 8px; margin: 20px 0;">
            <h3 style="color: #333; border-bottom: 2px solid #FFD700; padding-bottom: 10px;">Customer Details</h3>
            <table style="width: 100%; border-collapse: collapse;">
                <tr>
                    <td style="padding: 10px; font-weight: bold; width: 150px;">Name:</td>
                    <td style="padding: 10px;">{name}</td>
                </tr>
                <tr style="background-color: #f5f5f5;">
                    <td style="padding: 10px; font-weight: bold;">Email:</td>
                    <td style="padding: 10px;">{email}</td>
                </tr>
                <tr>
                    <td style="padding: 10px; font-weight: bold;">Phone:</td>
                    <td style="padding: 10px;">{phone}</td>
                </tr>
                <tr style="background-color: #f5f5f5;">
                    <td style="padding: 10px; font-weight: bold;">Amount:</td>
                    <td style="padding: 10px; color: #FFD700; font-size: 18px; font-weight: bold;">{amount}</td>
                </tr>
                <tr>
                    <td style="padding: 10px; font-weight: bold;">Submitted:</td>
                    <td style="padding: 10px;">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</td>
                </tr>
            </table>
        </div>
        
        <div style="background: #fff3cd; padding: 15px; border-radius: 8px; border-left: 4px solid #FFD700; margin: 20px 0;">
            <p style="margin: 0; font-size: 14px;">
                <strong>📸 Payment Screenshot:</strong> Attached to this email
            </p>
        </div>
        
        <div style="text-align: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #ddd;">
            <p style="color: #666; font-size: 12px;">
                This is an automated notification from GlobleXGPT Pro Plan System
            </p>
        </div>
    </div>
</body>
</html>
            """
            
            msg.attach(MIMEText(body, 'html'))
            
            # Attach screenshot
            try:
                # Extract base64 data from data URL
                if ',' in screenshot:
                    screenshot_data = screenshot.split(',')[1]
                else:
                    screenshot_data = screenshot
                
                # Decode base64
                image_data = base64.b64decode(screenshot_data)
                
                # Create attachment
                attachment = MIMEBase('application', 'octet-stream')
                attachment.set_payload(image_data)
                encoders.encode_base64(attachment)
                attachment.add_header('Content-Disposition', f'attachment; filename=payment_screenshot_{name.replace(" ", "_")}.png')
                msg.attach(attachment)
            except Exception as e:
                logger.error(f"Error attaching screenshot: {e}")
            
            # Send email
            if sender_password:
                try:
                    # Try Gmail SMTP
                    server = smtplib.SMTP('smtp.gmail.com', 587)
                    server.starttls()
                    server.login(sender_email, sender_password)
                    server.send_message(msg)
                    server.quit()
                    logger.info(f"Payment notification email sent successfully to {receiver_email}")
                except Exception as smtp_error:
                    logger.error(f"SMTP error: {smtp_error}")
                    # If email fails, still log the payment details
                    logger.info(f"Payment Details (Email Failed): Name={name}, Email={email}, Phone={phone}, Amount={amount}")
            else:
                # Log payment details if SMTP not configured
                logger.info(f"Payment Details (No SMTP): Name={name}, Email={email}, Phone={phone}, Amount={amount}")
                logger.warning("SMTP not configured. Payment details logged only.")
        
        except Exception as email_error:
            logger.error(f"Email sending error: {email_error}")
            # Continue even if email fails - we'll log the details
        
        # Log payment submission
        logger.info(f"Payment submission received: {name} ({email}) - {amount}")
        
        sheets_service.sync_user(
            email=email,
            name=name,
            phone=phone,
            amount=amount,
            plan_type="Pro (Payment)",
            expiry_date=(datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d'),
            ip_address=request.remote_addr
        )

        # Store in database if Supabase is configured
        if supabase:
            try:
                supabase.table('payment_submissions').insert({
                    "name": name,
                    "phone": phone,
                    "email": email,
                    "amount": amount,
                    "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }).execute()
                logger.info("Payment stored in Supabase")
            except Exception as db_error:
                logger.error(f"Supabase storage error: {db_error}")

        return jsonify({
            "success": True,
            "message": "Payment details submitted successfully! We will verify and upgrade your account soon."
        }), 200
        
    except Exception as e:
        logger.error(f"Submit payment error: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/admin_upgrade_user', methods=['POST'])
def admin_upgrade_user():
    """
    Secure admin route to upgrade a user and sync to Google Sheets.
    """
    data = request.json
    secret = data.get('secret_code') or data.get('admin_secret')
    email = (data.get('email') or "").strip().lower()
    name = data.get('name', 'N/A')
    
    # Simple secret check (should be more secure in production)
    if secret != os.getenv("ADMIN_SECRET"):
        return jsonify({"error": "Unauthorized"}), 401
    
    if not email:
        return jsonify({"error": "Email is required"}), 400
        
    # Sync to Google Sheets as PRO version
    success = sheets_service.sync_user(
        email=email,
        name=name,
        plan_type="Pro (Admin)",
        amount="Manual",
        expiry_date=(datetime.now() + timedelta(days=365)).strftime('%Y-%m-%d')
    )
    
    if success:
        return jsonify({
            "success": True,
            "message": f"User {email} successfully upgraded to PRO"
        }), 200
    else:
        return jsonify({
            "success": False,
            "error": "Failed to sync to Google Sheets"
        }), 500


# Register Globle-1 API Blueprint
from globle_api import globle_api
app.register_blueprint(globle_api, url_prefix='/api')
logger.info("[OK] Globle-1 API registered at /api/v1/*")

@app.route('/download_media')
def download_media():
    url = request.args.get('url')
    if not url:
        return "No URL provided", 400
    
    try:
        response = requests.get(url, stream=True, timeout=15)
        response.raise_for_status()
        
        # Get filename or default
        filename = url.split('/')[-1].split('?')[0] or f"GlobleXGPT-Download-{int(datetime.now().timestamp())}"
        if '.' not in filename:
            filename += ".png"
            
        return send_file(
            io.BytesIO(response.content),
            mimetype=response.headers.get('Content-Type', 'image/png'),
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        logger.error(f"Download Error: {e}")
        return redirect(url)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
