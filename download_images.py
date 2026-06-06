import requests
import os

ACCESS_KEY = "mte1PY5ucZXaym43nZHyaPag-A_eUtoFkLj7YK7FDIEs"

folder = "dataset/fashion_50"
os.makedirs(folder, exist_ok=True)

headers = {
    "Authorization": f"Client-ID {ACCESS_KEY}"
}

count = 0

for page in range(1, 11):  # pages 1 to 10

    params = {
        "query": "fashion clothing outfit",
        "page": page,
        "per_page": 10
    }

    response = requests.get(
        "https://api.unsplash.com/search/photos",
        headers=headers,
        params=params
    )

    data = response.json()

    if "results" not in data:
        print(data)
        break

    for item in data["results"]:

        img_url = item["urls"]["small"]

        img_data = requests.get(img_url).content

        with open(
            f"{folder}/img_{count}.jpg",
            "wb"
        ) as f:
            f.write(img_data)

        count += 1

print(f"Downloaded {count} images")