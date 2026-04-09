import os
import base64
from gtts import gTTS
import io

# Try to import edge-tts for higher quality neutral AI voices
try:
    import edge_tts
    import asyncio
    HAS_EDGE_TTS = True
except ImportError:
    HAS_EDGE_TTS = False

class GlobleTTSService:
    """
    Text-to-Speech service for GlobleXGPT.
    Supports both gTTS (Google) and Edge-TTS (Natural AI) with base64 output.
    """
    
    @staticmethod
    def generate_speech_base64(text, lang='en', voice=None):
        """
        Generates audio for given text and returns it as a base64 encoded string.
        By default, uses Edge-TTS if available for a more professional 'AI' sound.
        """
        if not text:
            return None
            
        # Strategy A: Use Edge-TTS (Premium Quality AI Voices)
        if HAS_EDGE_TTS:
            try:
                # Default to a friendly male AI voice if none specified
                # Some popular options: en-US-AndrewNeural, en-US-ChristopherNeural, en-IN-PrabhatNeural
                selected_voice = voice or "en-US-ChristopherNeural"
                
                communicate = edge_tts.Communicate(text, selected_voice)
                
                # We need to run this asynchronously as edge-tts is an async library
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                
                audio_data = b""
                for chunk in loop.run_until_complete( GlobleTTSService._async_get_audio(communicate) ):
                    if chunk["type"] == "audio":
                        audio_data += chunk["data"]
                
                loop.close()
                
                if audio_data:
                    b64 = base64.b64encode(audio_data).decode('utf-8')
                    return f"data:audio/mp3;base64,{b64}"
                    
            except Exception as e:
                print(f"[EDGE-TTS ERROR]: {e}. Falling back to gTTS...")

        # Strategy B: Fallback to gTTS (Standard Google TTS)
        try:
            tts = gTTS(text=text, lang=lang)
            fp = io.BytesIO()
            tts.write_to_fp(fp)
            fp.seek(0)
            
            b64 = base64.b64encode(fp.read()).decode('utf-8')
            return f"data:audio/mp3;base64,{b64}"
            
        except Exception as e:
            print(f"[GTTS ERROR]: {e}")
            return None

    @staticmethod
    async def _async_get_audio(communicate):
        """Helper to stream audio from edge-tts Communicate object."""
        chunks = []
        async for chunk in communicate.stream():
            chunks.append(chunk)
        return chunks

    @staticmethod
    def save_speech_to_file(text, filename="output.mp3", voice=None):
        """Generates speech and saves it directly to a local MP3 file."""
        import asyncio
        
        if HAS_EDGE_TTS:
            selected_voice = voice or "en-US-ChristopherNeural"
            communicate = edge_tts.Communicate(text, selected_voice)
            asyncio.run(communicate.save(filename))
            print(f"Speech saved to: {filename}")
        else:
            tts = gTTS(text=text, lang='en')
            tts.save(filename)
            print(f"Speech saved to: {filename} (via gTTS)")

if __name__ == "__main__":
    # Test Example
    text_to_speak = "Hello, I am GlobleX-GPT, your advanced AI assistant. How can I help you today?"
    
    print("Generating speech...")
    # 1. Test File saving
    GlobleTTSService.save_speech_to_file(text_to_speak, "test_speech.mp3")
    
    # 2. Test Base64 (useful for web apps)
    b64_output = GlobleTTSService.generate_speech_base64("Web mode activated.")
    if b64_output:
        print(f"Successfully generated base64 audio (Length: {len(b64_output)} chars)")
