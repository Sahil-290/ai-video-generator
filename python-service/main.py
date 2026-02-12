from tts_basic import text_to_speech
from image_gen import text_to_image
from video_builder import create_video_scene
from video_compiler import compile_scenes
from script_gen import generate_story


def generate_video(title,scene_count:int,job_id):

  scenes=generate_story(title,scene_count)


  for i, scene_text in enumerate(scenes, start=1):
    audio_path, duration = text_to_speech(scene_text, i)
   

    image_path = text_to_image(scene_text, i)
    video_path=create_video_scene(image_path,audio_path,i)

    print(f"Scene {i}")
    print(" Audio:", audio_path)
    print("Image", image_path)
    print("Video",video_path)
    print(" Duration:", duration)

  output_video_path=compile_scenes(job_id)
  return output_video_path

if __name__ == "__main__":
    generate_video("Earth is beautiful",3)

  
