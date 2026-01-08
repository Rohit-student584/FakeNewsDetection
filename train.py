import numpy as np
import pandas as pd
import string
import nltk
import pickle
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
nltk.download('stopwords')
tdif=TfidfVectorizer(  max_features=5000,
    ngram_range=(1, 2))
fake=pd.read_csv("C:\\Users\\ROHIT MUKHERJEE\\OneDrive\\Desktop\\Datasets\\Fake.csv")
real=pd.read_csv("C:\\Users\\ROHIT MUKHERJEE\\OneDrive\\Desktop\\Datasets\\True.csv")
fake['label']=0
real['label']=1
df=pd.concat([fake,real],ignore_index=True)
df['content']=df['title']+" "+df['text']
df.drop(columns=['title','text','date'],inplace=True)
df.drop_duplicates(keep='first',inplace=True)
# print(df.duplicated().sum())
df=pd.get_dummies(df,columns=['subject'],drop_first=True,dtype=int)
# print(df.head())
def remove_number(txt):
    txt=txt.lower()
    news=""
    for i in txt:
        if not i.isdigit():
            news+=i
    return news
def remove_punch(txt):
  return txt.translate(str.maketrans('', '', string.punctuation))
df['content']=df['content'].apply(remove_number)
df['content']=df['content'].apply(remove_punch)
stop_words=set(stopwords.words('english'))
def remove_stopwords(txt):
    words=txt.split()
    cleaned=[]
    for i in words:
        if i not in stop_words:
            cleaned.append(i)
    return " ".join(cleaned)
df['content']=df['content'].apply(remove_stopwords)
# print(df.head())
X=tdif.fit_transform(df['content'])
y=df['label']
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
model=LogisticRegression()
model.fit(X_train,y_train)
y_pred=model.predict(X_test)
acc=accuracy_score(y_test,y_pred)
# print(acc)
new_data={
    'text':"The World Health Organization said on Tuesday that it is continuing to monitor the spread of infectious diseases globally and emphasized the importance of vaccination, early detection, and international cooperation. Officials stated that further updates would be provided as more data becomes available."
    }
new_df=pd.DataFrame([new_data])
new_df['text']=new_df['text'].apply(remove_number)
new_df['text']=new_df['text'].apply(remove_punch)
new_df['text']=new_df['text'].apply(remove_stopwords)
X=tdif.transform(new_df['text'])
result=model.predict(X)
if(result==0):
    print("it is a fake news")
else:
    print("It is a real news")
pickle.dump(model,open('model.pkl','wb'))
pickle.dump(tdif,open('tdik.pkl','wb'))






