import base64
import os
import io
import asyncio
import edge_tts
from gtts import gTTS

class HindiTTSService:
    """
    Dedicated Hindi Text-to-Speech service for GlobleXGPT.
    Uses Edge-TTS for high-quality natural Hindi AI voices.
    """
    
    @staticmethod
    def generate_hindi_speech_base64(text, voice="hi-IN-MadhurNeural"):
        """
        Generates premium Hindi audio as a base64 string.
        Available Hindi Voices:
        - hi-IN-MadhurNeural (Male)
        - hi-IN-SwararaNeural (Female)
        """
        if not text:
            return None
            
        try:
            # Use Edge-TTS (Primary Recommendation)
            communicate = edge_tts.Communicate(text, voice)
            
            # Since edge-tts is async, we run it in a new loop
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            
            audio_data = b""
            # Stream the audio chunks
            async def get_audio():
                nonlocal audio_data
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        audio_data += chunk["data"]
            
            loop.run_until_complete(get_audio())
            loop.close()
            
            if audio_data:
                b64 = base64.b64encode(audio_data).decode('utf-8')
                return f"data:audio/mp3;base64,{b64}"
                
        except Exception as e:
            print(f"[HINDI-TTS EDGE FAIL]: {e}. Falling back to gTTS...")
            try:
                # Fallback to standard Google Hindi TTS
                tts = gTTS(text=text, lang='hi')
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)
                b64 = base64.b64encode(fp.read()).decode('utf-8')
                return f"data:audio/mp3;base64,{b64}"
            except Exception as ge:
                print(f"[HINDI-TTS GTTS FAIL]: {ge}")
                return None

if __name__ == "__main__":
    # Simple Local Test
    test_text = "नमस्ते, मैं आपका आधुनिक एआई सहायक हूँ। मैं आपकी कैसे मदद कर सकता हूँ?"
    print("Generating Hindi speech...")
    b64 = HindiTTSService.generate_hindi_speech_base64(test_text)
    if b64:
        print(f"Success! Hindi Audio Length: {len(b64)} chars")
