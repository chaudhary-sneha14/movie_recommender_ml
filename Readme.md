📽️ Movie Recommender System

A Machine Learning & NLP-based recommendation engine

📌 Overview

This project is a Movie Recommendation System built using a combination of:

Machine Learning

Natural Language Processing (NLP)

Content-Based Filtering

Collaborative Filtering (Surprise Library)

Deep Learning (TensorFlow / Keras)

It recommends movies based on user preferences by analyzing movie metadata, cast & crew, genres, keywords, and user rating patterns.

The application includes:
✔ Content-based recommendation
✔ Collaborative filtering (User–Item matrix)
✔ Deep learning model (optional)
✔ Interactive UI using Streamlit

🚀 Features
⭐ Content-Based Recommendation

Uses cosine similarity on processed metadata:

Genres

Keywords

Overview

Cast

Crew

⭐ Collaborative Filtering (Surprise)

Predicts ratings using:

SVD

KNNBasic

NormalPredictor

⭐ Deep Learning Model

Neural network for rating prediction using:

TensorFlow

Keras

⭐ Streamlit Web Application

User-friendly interface to select movies and get instant recommendations.

🧠 Tech Stack
Programming Language

Python

Libraries Used
Category	Libraries
Data Handling	pandas, numpy
Machine Learning	scikit-learn
NLP Processing	nltk
Visualization	matplotlib, seaborn
Collaborative Filtering	surprise
Deep Learning	tensorflow, keras
Web App	streamlit
Notebooks	jupyter
📂 Dataset

This project uses:

tmdb_5000_movies.csv

tmdb_5000_credits.csv

These contain metadata such as genres, cast, crew, plot, popularity, etc.

🛠️ Installation

Clone the repository:

Install dependencies:

pip install -r requirements.txt


Download NLTK data:

import nltk
nltk.download('punkt')
nltk.download('stopwords')

▶️ Run the Project
1. Generate similarity matrices (optional step)
python app.py

2. Run Streamlit app
streamlit run app.py

📊 Model Workflow
🧹 1. Data Cleaning

✔ Remove duplicates
✔ Handle missing values
✔ Parse JSON fields
✔ Select relevant metadata

📝 2. NLP Processing

✔ Tokenization
✔ Stemming
✔ Stopword removal
✔ Bag-of-words vectorization

🎯 3. Feature Engineering

✔ TF-IDF vectors
✔ Cosine similarity
✔ User–Item rating matrix

🤖 4. Model Building

Content-based filtering using cosine similarity

Collaborative filtering using Surprise SVD

NN model using Keras (optional)

🖥️ 5. Deployment

✔ Streamlit web interface


🧪 Future Enhancements

Hybrid filtering (content + collaborative)

Emotion-based movie recommendations

Deploy as a full web app (Heroku / Render / HuggingFace)

Add movie posters using TMDB API