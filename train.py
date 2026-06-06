import os
import pickle
import numpy as np
from feature_extractor import extract_features

image_folder = "dataset/fashion_50"

features = []
filenames = []

for file in os.listdir(image_folder):
    if file.endswith(".jpg"):
        path = os.path.join(image_folder, file)

        print("Processing:", file)

        feature = extract_features(path)

        features.append(feature)
        filenames.append(path)

# Create artifacts folder
os.makedirs("artifacts", exist_ok=True)

pickle.dump(features, open("artifacts/features.pkl", "wb"))
pickle.dump(filenames, open("artifacts/filenames.pkl", "wb"))

print("\n✅ Features saved successfully!")
print("Total Images:", len(features))