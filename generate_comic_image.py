import requests

prompt = """anime manga style beautiful chinese girl with long flowing black hair wearing white ancient chinese hanfu dress standing on cloud platform dark blue night sky with lightning flashes dramatic cinematic lighting cold blue tone 16:9 aspect ratio"""

response = requests.get(
    "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image",
    params={"prompt": prompt, "image_size": "landscape_16_9"}
)

if response.status_code == 200:
    with open("c:/Users/lilit/Documents/trae_projects/AI Learning/public/comic_scene.png", "wb") as f:
        f.write(response.content)
    print("Image saved successfully!")
else:
    print(f"Error: {response.status_code}")
    print(response.text)