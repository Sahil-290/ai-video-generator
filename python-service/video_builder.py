from moviepy import ImageClip, AudioFileClip
from pathlib import Path
from paths import VIDEO_DIR


def create_video_scene(image_path, audio_path, index):
  if not image_path or not audio_path:
    print("Audio or image path missing")
    return None
  
  video_path = VIDEO_DIR / f"scene_{index}.mp4"
  
  
  audio_clip=AudioFileClip(audio_path)
  image_clip=ImageClip(image_path).with_duration(audio_clip.duration)

  video_clip=image_clip.with_audio(audio_clip)

  video_clip.write_videofile(
    str(video_path),
    fps=24,
    codec='libx264',
    audio_codec='aac',
    ffmpeg_params=["-pix_fmt", "yuv420p"],
   
    #audio=True,
    #verbose=False,
    #logger=None
  )

  image_clip.close()
  audio_clip.close()
  video_clip.close()


  return str(video_path)
  

  
