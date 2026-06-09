# app.py

from flask import Flask, request, render_template,redirect,url_for
import os
os.environ["TF_USE_LEGACY_KERAS"] = "1"
import tensorflow as tf
import numpy as np
from transformers import BertTokenizer
import os
import re
from transformers import TFBertModel
from tensorflow.keras.models import load_model
import pandas as pd
import sqlite3
import re


from topic_modelling import Topic_modeling


app = Flask(__name__)


tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")
model = load_model("Models/bert_no_sampling.h5", custom_objects={"TFBertModel": TFBertModel})


label_classes = ['Extremely Negative', 'Extremely Positive', 'Negative', 'Neutral', 'Positive']

MAX_LEN = 128

def clean_text(text):
    text = text.lower()
    text = re.sub(r'https?://\S+|www\.\S+', ' ', text)
    text = re.sub(r'[^0-9a-z\s]', ' ', text)
    return text.strip()

def preprocess_text(text):
    cleaned_text = clean_text(text)
    tokens = tokenizer(
        [cleaned_text],
        max_length=MAX_LEN,
        padding='max_length',
        truncation=True,
        return_tensors="tf"
    )
    return tokens


@app.route('/predict', methods=['GET', 'POST'])
def predict():
    prediction = None
    topic_result = None
    if request.method == 'POST':
        input_text = request.form['text']
        print("Received text:", input_text)

        
        tokens = preprocess_text(input_text)
        preds = model.predict({
            'input_ids': tokens['input_ids'],
            'attention_mask': tokens['attention_mask']
        })

        pred_label = label_classes[np.argmax(preds)]
        prediction = f"Predicted Sentiment: {pred_label}"
        print("Sentiment Prediction:", prediction)

        
        df = pd.DataFrame({'sentence': [input_text]})
        topic_index, keywords = Topic_modeling(df)
        topic_keywords = ", ".join(keywords)
        topic_result = f"Dominant Topic: {topic_index} | Top Keywords: {topic_keywords}"
        print("Topic Modeling Result:", topic_result)

    return render_template('result.html', prediction=prediction, topic_result=topic_result)



@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "GET":
        return render_template("signup.html")
    else:
        username = request.form.get('user','')
        name = request.form.get('name','')
        email = request.form.get('email','')
        number = request.form.get('mobile','')
        password = request.form.get('password','')

        # Server-side validation
        username_pattern = r'^.{6,}$'
        name_pattern = r'^[A-Za-z ]{3,}$'
        email_pattern = r'^[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]{2,}$'
        mobile_pattern = r'^[6-9][0-9]{9}$'
        password_pattern = r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z]).{8,}$'

        if not re.match(username_pattern, username):
            return render_template("signup.html", message="Username must be at least 6 characters.")
        if not re.match(name_pattern, name):
            return render_template("signup.html", message="Full Name must be at least 3 letters, only letters and spaces allowed.")
        if not re.match(email_pattern, email):
            return render_template("signup.html", message="Enter a valid email address.")
        if not re.match(mobile_pattern, number):
            return render_template("signup.html", message="Mobile must start with 6-9 and be 10 digits.")
        if not re.match(password_pattern, password):
            return render_template("signup.html", message="Password must be at least 8 characters, with an uppercase letter, a number, and a lowercase letter.")

        con = sqlite3.connect('signup.db')
        cur = con.cursor()
        cur.execute("SELECT 1 FROM info WHERE user = ?", (username,))
        if cur.fetchone():
            con.close()
            return render_template("signup.html", message="Username already exists. Please choose another.")
        
        cur.execute("insert into `info` (`user`,`name`, `email`,`mobile`,`password`) VALUES (?, ?, ?, ?, ?)",(username,name,email,number,password))
        con.commit()
        con.close()
        return redirect(url_for('login'))

@app.route("/signin", methods=["GET", "POST"])
def signin():
    if request.method == "GET":
        return render_template("signin.html")
    else:
        mail1 = request.form.get('user','')
        password1 = request.form.get('password','')
        con = sqlite3.connect('signup.db')
        cur = con.cursor()
        cur.execute("select `user`, `password` from info where `user` = ? AND `password` = ?",(mail1,password1,))
        data = cur.fetchone()

        if data == None:
            return render_template("signin.html", message="Invalid username or password.")    

        elif mail1 == 'admin' and password1 == 'admin':
            return render_template("home.html")

        elif mail1 == str(data[0]) and password1 == str(data[1]):
            return render_template("home.html")
        else:
            return render_template("signin.html", message="Invalid username or password.")

@app.route('/')
def index():
	return render_template('index.html')

@app.route('/home')
def home():
	return render_template('home.html')

@app.route("/about")
def about():
    return render_template("about.html")

@app.route('/logon')
def logon():
	return render_template('signup.html')

@app.route('/login')
def login():
	return render_template('signin.html')




if __name__ == '__main__':
    app.run(debug=False)
