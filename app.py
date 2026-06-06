import streamlit as st
import pickle
from PIL import Image
import numpy as np
from feature_extractor import extract_features
from recommender import recommend

st.title("Fashion Recommender System")

uploaded_file = st.file_uploader(
    "Upload a fashion image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    with open("temp.jpg", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.image(uploaded_file, caption="Uploaded Image", width=250)

    features = extract_features("temp.jpg")

    results = recommend(features)

    st.subheader("Recommended Products")

    cols = st.columns(5)

    for i, (img_path, score) in enumerate(results):
        with cols[i]:
            st.image(img_path, use_container_width=True)
            st.write(f"{score:.2f}")