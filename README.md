# 🧠 AI Stress Detection App

A machine learning-powered web application that analyzes user text and detects stress levels, providing simple and actionable well-being suggestions.

---

## 🚀 Project Overview

This project uses Natural Language Processing (NLP) to classify whether a given text indicates **stress or no stress**. Based on the prediction, the app provides **personalized suggestions** to help users manage their mental well-being.

The application is built with:

* **Machine Learning (Scikit-learn)**
* **Streamlit (for interactive UI)**
* **TF-IDF Vectorization**

---

## 🎯 Key Features

* 🔍 Detects stress from user input text
* 📊 Displays prediction confidence score
* 💡 Provides actionable suggestions based on stress level
* 🎨 Clean and modern Streamlit UI
* ⚡ Fast and lightweight model inference

---

## 🧠 How It Works

1. User enters text into the application
2. Text is preprocessed (cleaning, normalization)
3. TF-IDF vectorizer converts text into numerical features
4. Trained ML model predicts stress level
5. App displays result with suggestions

---

## 🛠️ Tech Stack

* Python
* Scikit-learn
* Streamlit
* NumPy / Pandas
* Joblib

---

## 📁 Project Structure

```
stress-detector/
│
├── app.py                     # Streamlit UI
├── requirements.txt
├── README.md
│
├── model/
│   └── stress_model_complete.pkl   # Model + TF-IDF vectorizer
│
├── utils/
│   ├── preprocess.py
│   └── predict.py
│
└── assets/
    └── style.css
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/stress-detector.git
cd stress-detector
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application

```bash
streamlit run app.py
```

---

## 📊 Example Use Case

**Input:**

> "I feel overwhelmed and anxious about my exams."

**Output:**

* ⚠️ Stress Detected
* 💡 Suggestions: Meditation, taking breaks, talking to someone

---


## 🌟 Future Improvements

* Multi-level stress classification (Low / Moderate / High)
* Chatbot-style conversational interface
* Deployment on cloud (Streamlit Cloud / AWS)
* Integration with mental health resources

---

## 🙌 Acknowledgements

* Open-source ML & NLP libraries
* Streamlit for rapid UI development

---

⭐ If you found this project useful, consider giving it a star!
