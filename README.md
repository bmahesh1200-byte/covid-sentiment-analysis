# Sentiment Analysis of COVID-19 Tweets Using Enhanced Transformer Models for Fine-Grained Classification

This project is a web-based application built with **Flask** that performs fine-grained penta-class sentiment analysis and topic modeling on COVID-19 related tweets. It uses a fine-tuned **BERT (Bidirectional Encoder Representations from Transformers)** model to classify tweet sentiments and **Latent Dirichlet Allocation (LDA)** to extract dominant topics and keywords.

## Features

- **Fine-Grained Sentiment Analysis**: Classifies tweet sentiments into 5 categories: 
  - Extremely Negative
  - Negative
  - Neutral
  - Positive
  - Extremely Positive
- **Topic Modeling**: Analyzes the input text using TF-IDF and LDA to determine the dominant topic and extract the top keywords associated with it.
- **User Authentication**: Secure sign-up and sign-in functionality using an SQLite database with validation for usernames, names, emails, mobile numbers, and passwords.
- **Web Interface**: User-friendly web interface with home, about, result, login, and registration pages.

## Technologies Used

- **Web Framework**: Flask (Python)
- **Deep Learning / NLP Models**: 
  - TensorFlow / Keras (for the BERT classification model)
  - Hugging Face `transformers` (for `BertTokenizer` and `TFBertModel`)
- **Machine Learning / NLP (Topic Modeling)**:
  - `scikit-learn` (`LatentDirichletAllocation`, `TfidfVectorizer`)
  - `nltk` (Tokenization, Lemmatization, Stopwords)
- **Data Manipulation**: `pandas`, `numpy`
- **Database**: SQLite3 (`signup.db`)
- **Frontend**: HTML, CSS (templates/ and static/)

## Prerequisites

Before running the application, ensure you have the required dependencies installed. You can install them using `pip`:

```bash
pip install flask tensorflow transformers pandas numpy scikit-learn nltk
```

*Note: The first time you run the topic modeling script, you may need to download NLTK data (like stopwords and wordnet).*
```python
import nltk
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('wordnet')
```

## Project Structure

```text
├── app.py                   # Main Flask application
├── topic_modelling.py       # Topic modeling module (TF-IDF + LDA)
├── test_flask.py            # Simple test script for Flask templates
├── signup.db                # SQLite database for user accounts
├── Models/                  # Directory containing the saved BERT model
│   └── bert_no_sampling.h5
├── templates/               # HTML templates (index, home, about, signin, signup, result)
├── static/                  # Static assets (CSS, JS, images)
└── Notebook.ipynb           # Jupyter Notebook with EDA, Model Training, and Evaluation
```

## How to Run the Application

1. **Clone the repository** (if applicable) and navigate to the project directory.
2. **Ensure the model exists**: Make sure the BERT model `bert_no_sampling.h5` is placed inside the `Models/` folder.
3. **Run the Flask application**:
   ```bash
   python app.py
   ```
4. **Access the Web App**: Open your web browser and go to `http://127.0.0.1:5000/`.

## Usage
- **Sign Up / Sign In**: Register for an account or log in. You can also use the default admin credentials (`admin` / `admin`) if they are set up.
- **Predict**: Once logged in, navigate to the prediction page, enter a COVID-19 related tweet or text, and submit.
- **Results**: The app will display the **Predicted Sentiment** and the **Dominant Topic** along with its top keywords.

## License

This project is open-source. Feel free to modify and use it for your own research or development.
