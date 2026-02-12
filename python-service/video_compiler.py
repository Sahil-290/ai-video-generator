from moviepy import VideoFileClip,concatenate_videoclips
from pathlib import Path
from paths import VIDEO_DIR

def compile_scenes(job_id):
  clips=[]
  scenes=sorted(VIDEO_DIR.glob("scene_*.mp4"),key=lambda p:int(p.stem.split('_')[1]))

  for scene in scenes:
    clips.append(VideoFileClip(str(scene)))


  final_clip = concatenate_videoclips(
        clips,
        method="compose"
    )
  final_video_path=VIDEO_DIR/f"{job_id}.mp4"
  final_clip.write_videofile(
        str(final_video_path),
        fps=24,
        codec="libx264",
        audio_codec="aac",
        ffmpeg_params=["-pix_fmt", "yuv420p"]
    )
  for clip in clips:
        clip.close()
  final_clip.close()

  print("Successfullycreated final video")
  return final_video_path

  

  
