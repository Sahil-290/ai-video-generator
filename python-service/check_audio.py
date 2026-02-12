from moviepy import VideoFileClip

clip = VideoFileClip("videos/scene_1.mp4")
print("Has audio:", clip.audio is not None)

if clip.audio:
    print("Audio duration:", clip.audio.duration)

clip.close()
