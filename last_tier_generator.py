import requests
import base64
import os
import random
import time
from datetime import datetime

# Try to use gradio_client for video fallbacks (accesses free HuggingFace spaces)
try:
    from gradio_client import Client as GradioClient
    HAS_GRADIO = True
except ImportError:
    HAS_GRADIO = False

class LastTierGenerator:
    """
    The 'Last Tier' AI Generator for GlobleXGPT.
    Designed to be a reliable fallback that provides:
    1. Image Generation (via Pollinations/HuggingFace Free)
    2. Video Generation (via huggingface spaces/gradio)
    """

    @staticmethod
    def generate_image(prompt, aspect_ratio="1:1", seed=None, image_url=None):
        """
        Generates an image using a free, no-key-required last-tier pipeline.
        """
        try:
            if not seed:
                seed = random.randint(0, 999999)
            
            # If image_url is provided, we might want to do image-to-image, 
            # but for a basic last-tier, we'll focus on text-to-image.
            
            w, h = 1024, 1024
            if aspect_ratio == "16:9": w, h = 1280, 720
            elif aspect_ratio == "9:16": w, h = 720, 1280
            
            image_url_out = f"https://pollinations.ai/p/{prompt}?width={w}&height={h}&seed={seed}&nologo=true&model=flux"
            
            response = requests.get(image_url_out, timeout=40)
            if response.status_code == 200:
                b64 = base64.b64encode(response.content).decode('utf-8')
                return f"data:image/jpeg;base64,{b64}"
            return None
        except Exception as e:
            print(f"[Last-Tier Image Error]: {e}")
            return None

    @staticmethod
    def generate_video(prompt, duration=5, image_url=None):
        """
        Generates a video using free HuggingFace Space fallbacks.
        """
        if not HAS_GRADIO:
            return None
        try:
            client = GradioClient("ali-vilab/modelscope-text-to-video-synthesis")
            result = client.predict(
                prompt=prompt,
                api_name="/predict"
            )
            if os.path.exists(result):
                with open(result, "rb") as video_file:
                    v_b64 = base64.b64encode(video_file.read()).decode('utf-8')
                    return f"data:video/mp4;base64,{v_b64}"
            return None
        except Exception as e:
            print(f"[Last-Tier Video Error]: {e}")
            return None

if __name__ == "__main__":
    # Test
    print("Testing Last Tier Image Gen...")
    img = LastTierGenerator.generate_image("A futuristic city in space")
    if img:
        print(f"Success! Image generated (Base64 length: {len(img)})")
    
    print("\nTesting Last Tier Video Gen (requires gradio-client)...")
    vid = LastTierGenerator.generate_video("A calm ocean wave at sunset")
    if vid:
        print(f"Success! Video generated (Base64 length: {len(vid)})")
