import os
from dotenv import load_dotenv
from openai import OpenAI
from llm_script import generate_text
load_dotenv()




def generate_story(title, num_scenes):
  
    prompt = (
        f"Write a short story titled '{title}'. "
        f"Split it into exactly {num_scenes} scenes. "
        f"Each scene should be 2-3 sentences. "
        f"Return ONLY the scene texts, numbered."
    )
    raw_text=generate_text(prompt)

    if not raw_text:
        raise RuntimeError("LLM failed to generate story text")

    
    scenes = []
    for line in raw_text.split("\n"):
            line = line.strip()
            if line and line[0].isdigit():
                scenes.append(line.split(".", 1)[1].strip())

       
    if len(scenes) != num_scenes:
            raise ValueError("Scene count mismatch")

    return scenes

  

        
     
