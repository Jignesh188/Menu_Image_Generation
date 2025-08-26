from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import os
import json
import base64
from PIL import Image
import io
import torch
from diffusers import StableDiffusionPipeline
import google.generativeai as genai
from dotenv import load_dotenv
import re
import uuid

load_dotenv()

app = FastAPI()

menu_cache = {}

genai.configure(api_key=os.getenv("GEMINI_API_KEY", "YOUR_API_KEY"))

templates = Jinja2Templates(directory="templates")

def clean_filename(filename):
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    return filename.replace(' ', '_').lower()

async def extract_menu_with_genai(image_data):
    try:
        image = Image.open(io.BytesIO(image_data))
        model = genai.GenerativeModel('gemini-1.5-flash')

        prompt = """
                You are given an image of a restaurant menu.
                Your task is to extract all food categories and their items.

                For each item:
                - Extract the original name (e.g., in Urdu, Arabic, or any local language).
                - Translate the name to English.
                - Format the name as: "English Name / Original Name" if both are available.
                - If only one language is present, just return that name.
                - Extract the description if available and translate it to English.
                - Extract the price if available.

                If a category name is not visible, skip it or return an empty string.

                Return only valid JSON in this format:
                [
                {
                    "category": "Category Name (empty string if not visible)",
                    "items": [
                    {
                        "name": "Item Name in English / اردو نام (if multiple languages present)",
                        "description": "Description in English (or empty string if not available)",
                        "price": "Price (or empty string if not available)"
                    }
                    ]
                }
                ]

                Important:
                - Output only valid JSON.
                - No markdown, no code block, no explanation.
                - Do not include extra text before or after the JSON.
                """

        response = model.generate_content([prompt, image])
        response_text = response.text.strip()

        json_match = re.search(r"```json\s*(.*?)\s*```", response_text, re.DOTALL)
        if json_match:
            json_data = json_match.group(1)
        else:
            json_data = response_text

        try:
            menu_data = json.loads(json_data)
        except Exception as e:
            print("Gemini returned invalid JSON:", response_text)
            return []

        converted_items = []
        for category in menu_data:
            category_name = category.get("category") or "other Items"
            for item in category.get("items", []):
                converted_items.append({
                    "food": item.get("name", ""),
                    "description": item.get("description", ""),
                    "price": item.get("price", ""),
                    "category": category_name
                })

        return converted_items

    except Exception as e:
        print(f"Error extracting menu with genai: {e}")
        return []

async def generate_enhanced_food_images(menu_items):
    try:
        pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5")
        pipe = pipe.to("cuda" if torch.cuda.is_available() else "cpu")
    except Exception as e:
        print(f"Error loading model: {e}")
        return {}

    image_data = {}
    for item in menu_items:
        food_name = item["food"]
        description = item.get("description", "")

        prompt = (
            f"High-quality professional food photography of {food_name}, "
            f"{description}. "
            "Plated beautifully on a restaurant table, vibrant colors, natural lighting, shallow depth of field, "
            "garnished, appetizing, trending on food blogs, ultra-realistic, 4k."
        )

        try:
            image = pipe(prompt, num_inference_steps=20).images[0]
            buffered = io.BytesIO()
            image.save(buffered, format="PNG")
            img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
            image_data[food_name] = f"data:image/png;base64,{img_str}"
        except Exception as e:
            print(f"Error generating image for {food_name}: {e}")
            continue

    return image_data

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/upload-menu/")
async def upload_menu(files: list[UploadFile] = File(...)):
    try:
        all_menu_items = []
        for file in files:
            contents = await file.read()
            menu_items = await extract_menu_with_genai(contents)
            all_menu_items.extend(menu_items)

        if not all_menu_items:
            return JSONResponse({"error": "No menu items extracted"}, status_code=400)

        image_data = await generate_enhanced_food_images(all_menu_items)

        menu_id = str(uuid.uuid4())
        menu_cache[menu_id] = {
            "menu_items": all_menu_items,
            "image_data": image_data
        }

        return JSONResponse({"menu_id": menu_id})

    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

@app.get("/get-menu/{menu_id}")
async def get_menu(menu_id: str):
    menu_data = menu_cache.get(menu_id)
    if not menu_data:
        return JSONResponse({"error": "Menu not found"}, status_code=404)

    return JSONResponse(menu_data)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)
