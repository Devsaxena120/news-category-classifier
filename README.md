# 📰 News Category Classifier

A Machine Learning based News Category Classifier that predicts the category of a news article using **Natural Language Processing (NLP)** and **TF-IDF Vectorization**. The application is built with **Python**, **Scikit-learn**, and **Streamlit**, allowing users to classify news articles through a simple web interface.

---

## 📌 Features

- 📰 Classifies news articles into predefined categories
- 🤖 Machine Learning powered prediction
- ✍️ User-friendly text input interface
- ⚡ Fast and interactive Streamlit web application
- 📊 NLP-based text preprocessing and feature extraction

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- NLTK
- TF-IDF Vectorizer
- Pickle

---

## 📂 Project Structure

```
news-category-classifier/
│
├── app.py                     # Streamlit application
├── train_model.ipynb          # Model training notebook
├── news_model.pkl             # Trained ML model
├── vectorizer.pkl             # TF-IDF vectorizer
├── news_dataset.csv           # Dataset
├── requirements.txt           # Required libraries
├── README.md                  # Project documentation
├── LICENSE
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/de-saxena/news-category-classifier.git
```

### 2. Navigate to the project folder

```bash
cd news-category-classifier
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## 📖 How It Works

1. Enter a news article or headline.
2. The text is preprocessed using NLP techniques.
3. The TF-IDF Vectorizer converts the text into numerical features.
4. The trained Machine Learning model predicts the news category.
5. The predicted category is displayed instantly.

---

## 🧠 Machine Learning Workflow

- Data Collection
- Text Preprocessing
- Tokenization
- Stopword Removal
- TF-IDF Vectorization
- Model Training
- Model Evaluation
- Category Prediction

---

## 📊 Technologies Used

- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Text Classification
- Machine Learning
- Data Preprocessing
- Streamlit Deployment

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
Home Page
Prediction Result
```

---

## 🔮 Future Improvements

- Support for multiple languages
- Deep Learning models (LSTM/BERT)
- News sentiment analysis
- Confidence score for predictions
- News summarization
- Batch prediction using CSV upload
- Deploy on Streamlit Community Cloud

---

## 👨‍💻 Author

**Dev Saxena**

- GitHub: https://github.com/de-saxena

---

## ⭐ Support

If you found this project helpful, please consider giving it a **Star ⭐** on GitHub.

---

## 📜 License

This project is licensed under the MIT License.
