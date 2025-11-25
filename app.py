import streamlit as st
import pickle
import pandas as pd

# Load movies and similarity matrix
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Function to recommend movies
def recommend(movie):
    # Find index of selected movie
    movie_index = movies[movies['title'] == movie].index[0]
    
    # Get similarity scores for that movie
    distances = similarity[movie_index]
    
    # Sort movies by similarity (highest first), skip itself, take top 5
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    # Get the movie titles for recommendations
    recommended_movie = []
    for i in movie_list:
        recommended_movie.append(movies.iloc[i[0]].title)
    return recommended_movie

# Streamlit UI
st.title('Movie Recommender System')

selected_movie_name = st.selectbox(
    'Select a movie',
    movies['title'].values
)

if st.button('Recommend'):
    recommendations_movie = recommend(selected_movie_name)
    st.write("Top Recommendations:")
    for movie in recommendations_movie:
        st.write(movie)
