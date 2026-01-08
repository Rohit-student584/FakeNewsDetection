# Fake News Detection System

This project detects whether a news article is **Fake** or **Real** using
Machine Learning and Natural Language Processing.

## 🔍 Dataset
- ISOT Fake and Real News Dataset
- Fake.csv → Fake news
- True.csv → Real news

## ⚙️ Technologies Used
- Python
- Pandas, NumPy
- NLTK
- TF-IDF Vectorization
- Logistic Regression
- Streamlit

## 🚀 Features
- Text preprocessing (lowercasing, stopword removal, punctuation removal)
- TF-IDF with unigram & bigram features
- Logistic Regression classifier
- 99% accuracy on test data
- Streamlit web interface for live testing

## 🧪 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
