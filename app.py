import streamlit as st
import pickle
from nltk.corpus import stopwords
import string
import nltk
nltk.download('stopwords')
model=pickle.load(open('model.pkl','rb'))
tdik=pickle.load(open('tdik.pkl','rb'))
st.title('Fake/Real News Detection App')
def remove_number(txt):
    txt=txt.lower()
    news=""
    for i in txt:
        if not i.isdigit():
            news+=i
    return news
def remove_punch(txt):
  return txt.translate(str.maketrans('', '', string.punctuation))
stop_words=set(stopwords.words('english'))
def remove_stopwords(txt):
    words=txt.split()
    cleaned=[]
    for i in words:
        if i not in stop_words:
            cleaned.append(i)
    return " ".join(cleaned)
input_text=st.text_input("Enter Message")
if st.button("Predict"):
    remove_number1=remove_number(input_text)
    remove_punch1=remove_punch(remove_number1)
    remove_stopwords1=remove_stopwords(remove_punch1)
    vector_fit=tdik.transform([remove_stopwords1])
    result=model.predict(vector_fit)
    if(result==0):
        st.header("It is fake news")
    else:
        st.header("It is real news")


