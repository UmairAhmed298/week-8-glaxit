import requests

BASE_URL = "http://127.0.0.1:8000/predict"

test_posts = [
    "I absolutely loved the new update, everything works so smoothly now!",
    "This app keeps crashing and it's driving me crazy.",
    "The weather today is cloudy with a chance of rain.",
    "Oh great, another update that breaks everything. Just perfect.",
    "I guess it's fine, not sure really.",
]

for text in test_posts:
    response = requests.post(BASE_URL, json={"text": text})
    print(f"Text: {text}")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print("-" * 60)