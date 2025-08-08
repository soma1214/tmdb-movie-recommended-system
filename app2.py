import streamlit as st
import pickle
import pandas as pd

import requests


def recommend(movie):
    movie_index=movies[movies['title']==movie].index[0]
    distances=similarity[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

    recommend_movies=[]
    for i in movies_list:
        movie_id=i[0]
        #fetch poster
        recommend_movies.append(movies.iloc[i[0]].title)
    return recommend_movies

movies_dict=pickle.load(open("movies_dict.pkl","rb"))
movies=pd.DataFrame(movies_dict)
similarity=pickle.load(open('similarity.pkl','rb'))

st.title('Movie Recommender System')

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

#selected_movie_name=st.selectbox('How would like to be contacted?',movies['title'].values)

if st.button('Recommend'):
    recommendations=recommend(selected_movie)
    for i in recommendations:
       st.write(i)
    