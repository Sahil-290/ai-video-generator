#from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
load_dotenv()
from paths import IMAGE_DIR


HUGGINGFACE_TOKEN =os.environ["HUGGINGFACE_TOKEN"]
BASE_PROMPT = (
    "cinematic wide shot, realistic photography, soft natural lighting, "
    "consistent color grading, shallow depth of field, 4k, high detail"
)


client = InferenceClient(
    provider="nscale",
    api_key=HUGGINGFACE_TOKEN
)



def wrap_text(text, draw, font, max_width):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + (" " if current_line else "") + word
        bbox = draw.textbbox((0, 0), test_line, font=font)
        line_width = bbox[2] - bbox[0]

        if line_width <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    return lines


def draw_text_box(image, text):
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    img_width, img_height = image.size
    margin_x = 40
    max_text_width = img_width - (2 * margin_x)

    lines = wrap_text(text, draw, font, max_text_width)

    bbox = draw.textbbox((0, 0), "Ay", font=font)
    line_height = (bbox[3] - bbox[1]) + 6

    text_block_height = line_height * len(lines)

    start_y = img_height - text_block_height - 40
    start_x = margin_x

    padding = 10
    box_top = start_y - padding
    box_bottom = start_y + text_block_height + padding
    box_left = start_x - padding
    box_right = img_width - start_x + padding

    draw.rectangle(
        [box_left, box_top, box_right, box_bottom],
        fill=(0, 0, 0)
    )

    y = start_y
    for line in lines:
        draw.text((start_x, y), line, font=font, fill=(255, 255, 255))
        y += line_height

    return image


#returning fallback image
def generate_fallback_image():
    image = Image.new("RGB", (512, 512), (189, 211, 255)) 
    return image


#saving scene path
def save_scene(index,image):
  filename=f"scene{index}.png"
  file_path=IMAGE_DIR/filename

  image.save(file_path)

  return str(file_path)

#Stability call
def generate_image_stability(scene):

  prompt=f"{BASE_PROMPT},{scene}"
  image = client.text_to_image(
    prompt,
    model="stabilityai/stable-diffusion-xl-base-1.0",
  )
  return image


def text_to_image(scene_text, index):
    if not scene_text or not scene_text.strip():
        print("No valid text provided. Using fallback image")
        image = generate_fallback_image()
        image = draw_text_box(image,scene_text)
        return save_scene(index, image)

    try:
        image = generate_image_stability(scene_text)

        if image is None:
            print("HF returned None. Using fallback image.")
            image = generate_fallback_image()

    except Exception as e:
        print(f"Hugging Face error: {e}")
        image = generate_fallback_image()

    image = draw_text_box( image,scene_text)
    return save_scene(index, image)



  