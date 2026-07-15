import requests
import json
import time
import os

COMFYUI_URL = "http://127.0.0.1:8188"

def upload_image(image_path):
    with open(image_path, "rb") as f:
        files = {"image": (os.path.basename(image_path), f, "image/png")}
        response = requests.post(f"{COMFYUI_URL}/upload/image", files=files)
    return response.json()

def create_seedance_workflow(image_path, prompt, duration=5, api_key=""):
    uploaded = upload_image(image_path)
    image_name = uploaded["name"]
    
    workflow = {
        "3": {
            "class_type": "LoadImage",
            "inputs": {
                "image": f"image/{image_name}"
            }
        },
        "4": {
            "class_type": "Seedance2ApiKey",
            "inputs": {
                "api_key": api_key
            }
        },
        "5": {
            "class_type": "Seedance2ImageToVideo",
            "inputs": {
                "api_key": ["4", 0],
                "image_tensors": ["3", 0],
                "prompt": prompt,
                "aspect_ratio": "16:9",
                "quality": "high",
                "duration": duration
            }
        },
        "6": {
            "class_type": "Seedance2VideoSaver",
            "inputs": {
                "video_url": ["5", 0],
                "save_subfolder": "",
                "filename_prefix": "seedance_output"
            }
        }
    }
    
    return workflow

def queue_prompt(workflow):
    data = {
        "prompt": workflow,
        "client_id": "seedance_video_client"
    }
    response = requests.post(f"{COMFYUI_URL}/prompt", json=data)
    return response.json()

def get_history(prompt_id):
    response = requests.get(f"{COMFYUI_URL}/history/{prompt_id}")
    return response.json()

def download_video(video_url, save_path):
    response = requests.get(video_url, stream=True)
    with open(save_path, "wb") as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    return save_path

def generate_video(image_path, prompt, duration=5, api_key=""):
    print(f"Uploading image: {image_path}")
    workflow = create_seedance_workflow(image_path, prompt, duration, api_key)
    
    print("Queuing prompt...")
    result = queue_prompt(workflow)
    print("API response:", result)
    
    if "prompt_id" not in result:
        print(f"Error: {result}")
        return None
    
    prompt_id = result["prompt_id"]
    print(f"Prompt ID: {prompt_id}")
    
    print("Waiting for generation to complete...")
    while True:
        history = get_history(prompt_id)
        if prompt_id in history:
            status = history[prompt_id].get("status", {})
            if status.get("completed"):
                outputs = history[prompt_id].get("outputs", {})
                for node_id, node_output in outputs.items():
                    if "video_url" in node_output:
                        video_url = node_output["video_url"]
                        print(f"Video generated: {video_url}")
                        save_path = os.path.join(os.path.dirname(image_path), "seedance_output.mp4")
                        download_video(video_url, save_path)
                        print(f"Video saved to: {save_path}")
                        return save_path
                    elif "video" in node_output:
                        video_data = node_output["video"]
                        print(f"Video generated (base64): {len(video_data)} bytes")
                        save_path = os.path.join(os.path.dirname(image_path), "seedance_output.mp4")
                        import base64
                        with open(save_path, "wb") as f:
                            f.write(base64.b64decode(video_data))
                        print(f"Video saved to: {save_path}")
                        return save_path
            elif status.get("failed"):
                print("Generation failed!")
                return None
        time.sleep(3)

if __name__ == "__main__":
    image_path = "c:/Users/lilit/Documents/trae_projects/AI Learning/generated_image.png"
    
    prompt = """@image1 is a beautiful Chinese-style female character standing on a cloud platform. 
The camera slowly tilts upward, revealing a dramatic dark blue night sky filled with continuous lightning flashes. 
The woman's white dress flows gently in the wind. Distant celestial figures sway slightly in retreat. 
The sect leader's robes flutter subtly. The atmosphere is somber with deep thunder and flickering light. 
Dark clouds drift slowly across the sky. The overall mood is tragic and oppressive. 
5 seconds cinematic video, smooth camera movement, 16:9 aspect ratio, cold blue lighting tone."""
    
    generate_video(image_path, prompt, duration=5)