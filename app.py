import streamlit as st
import pickle
import re


model = pickle.load(open("news_model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))


def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]','',text)
    return text

st.title("News Category Classifier")

news = st.text_area("Enter News Text")

if st.button("Predict Category"):

    clean = clean_text(news)
    vector = vectorizer.transform([clean])
    prediction = model.predict(vector)
    st.success("Category: " + prediction[0])


