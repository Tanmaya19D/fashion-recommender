# Fashion Recommender System

A content-based fashion recommendation system built using MobileNetV2 and cosine similarity.

## Features

- Upload a fashion image
- Extract deep features using MobileNetV2
- Find visually similar products
- Display top recommendations
- Streamlit web interface

## Tech Stack

- Python
- TensorFlow / Keras
- MobileNetV2
- Scikit-learn
- Streamlit

## Dataset

- 500+ fashion images

## Run Locally

```bash
pip install -r requirements.txt
python train.py
streamlit run app.py