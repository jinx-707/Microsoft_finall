import requests

API_URLS = {
    "stairs": "https://detect.roboflow.com/stairs-lusiz-ydka4/1?api_key=Qmr1K2CkeGUoEFjfEJvn",
    "hallways": "https://detect.roboflow.com/hall-lgh2b-tcnin/2?api_key=Qmr1K2CkeGUoEFjfEJvn",
    "doors": "https://detect.roboflow.com/doors-xbzaj-hbokf/4?api_key=rAPgd7z8fy90FMC7RvEQ",
    "windows":"https://detect.roboflow.com/windows-kgiak-ql3ky/1?api_key=rAPgd7z8fy90FMC7RvEQ"
}

def detect_all(image_path):
    results = {}

    for name, url in API_URLS.items():
        with open(image_path, "rb") as f:
            response = requests.post(url, files={"file": f})
        results[name] = response.json()

    combined = []

    for model, data in results.items():
        if "predictions" in data:
            for p in data["predictions"]:
                p["model"] = model
                combined.append(p)

    return combined