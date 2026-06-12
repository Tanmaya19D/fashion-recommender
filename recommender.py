import pickle
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

# Load saved features and filenames
features = pickle.load(open("artifacts/features.pkl", "rb"))
filenames = pickle.load(open("artifacts/filenames.pkl", "rb"))

def recommend(query_feature, top_n=5):
    similarities = cosine_similarity(
        [query_feature],
        features
    )[0]

    indices = np.argsort(similarities)[::-1]

    recommended = []

    # Skip first result (same image)
    for idx in indices[1:top_n+1]:
        recommended.append(
            (filenames[idx], similarities[idx])
        )

    return recommended