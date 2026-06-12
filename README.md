# Fashion Recommender System 👗

A content-based Fashion Recommendation System that suggests visually similar fashion products using deep learning and computer vision techniques.

## Overview

This project uses a pre-trained MobileNetV2 model to extract image embeddings from fashion product images. When a user uploads an image, the system computes feature vectors and retrieves the most visually similar products using cosine similarity.

## Features

* Upload fashion product images
* Deep feature extraction using MobileNetV2
* Content-based image recommendation
* Cosine similarity search
* Interactive Streamlit web interface
* Fast recommendation generation

## Tech Stack

* Python
* TensorFlow / Keras
* MobileNetV2
* NumPy
* Scikit-learn
* Streamlit
* Pickle

## Dataset

* 500+ fashion product images
* Images processed and converted into feature embeddings
* Feature vectors stored for efficient retrieval

## Project Structure

fashion-recommender/

├── app.py

├── train.py

├── recommender.py

├── feature_extractor.py

├── test_recommender.py

├── artifacts/

│   ├── features.pkl

│   └── filenames.pkl

├── dataset/

│   └── fashion_50/

├── models/

├── utils/

└── README.md

## How It Works

1. User uploads a fashion image.
2. MobileNetV2 extracts deep image features.
3. Cosine similarity compares the uploaded image with stored embeddings.
4. Top similar fashion products are retrieved.
5. Recommendations are displayed in the Streamlit interface.

## Installation

git clone https://github.com/Tanmaya19D/fashion-recommender.git
cd fashion-recommender

pip install -r requirements.txt

## Train Model

python train.py


## Run Application

streamlit run app.py


## Results

The system successfully recommends visually similar fashion items using deep feature embeddings and cosine similarity.

## Future Improvements

* Deploy on Streamlit Cloud
* Add category filtering
* Improve recommendation quality using fine-tuned models
* Add product metadata recommendations
* Support larger datasets

## Author

Tanmaya Deshpande
