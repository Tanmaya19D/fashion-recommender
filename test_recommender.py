from feature_extractor import extract_features
from recommender import recommend

query_image = "dataset/fashion_50/img_0.jpg"

query_feature = extract_features(query_image)

results = recommend(query_feature)

print("\nTop Recommendations:\n")

for path, score in results:
    print(path, " -> ", round(score, 4))