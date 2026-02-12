from gtts import gTTS
from moviepy import AudioFileClip
from paths import AUDIO_DIR




def text_to_speech(text,index,fallback_duration=5.0):
    if not text or not text.strip():
        print("No valid text provided. Audio not generated")
        return None,fallback_duration
    
    filename=f"Scene{index}.mp3"
    file_path=AUDIO_DIR/filename

    # Generate audio
    tts = gTTS(text=text, lang="en")
    tts.save(str(file_path))

    # Calculate duration
    try:
        clip=AudioFileClip(file_path)
        duration=clip.duration
        clip.close()
        if duration<=0:
            duration=fallback_duration

    
    except Exception:
        duration=fallback_duration

    return str(file_path),duration



