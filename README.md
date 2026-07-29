<div align="center">

# 🏀 DeepPitch
### AI-Powered NBA Finals Prediction & Analytics

Predict whether an NBA Finals series will end in a **Sweep (4–0)** using Machine Learning and interactive analytics.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-success?style=for-the-badge)

</div>

---

# 📖 Overview

DeepPitch is an end-to-end Machine Learning application that analyzes historical NBA Finals data and predicts whether a championship series is likely to finish as a **4–0 sweep**.

The project includes:

- Data Cleaning Pipeline
- Feature Engineering
- Random Forest Classification
- Interactive Streamlit Dashboard
- Model Retraining Pipeline

This project was originally developed for the **AQX Sports Analytics Data Bowl 2.0 Hackathon**.

---

# ✨ Features

✅ Automatic data cleaning

✅ Missing value handling

✅ Feature encoding

✅ Random Forest based prediction

✅ Interactive Streamlit dashboard

✅ Retrain model with new data

✅ Modular project architecture

---

# 🎯 Problem Statement

Can historical NBA Finals statistics predict whether an upcoming Finals series will become a complete sweep?

DeepPitch learns patterns from previous NBA Finals, team statistics, MVP records, and engineered features to estimate the probability of a sweep.

---

# 🧠 Machine Learning Pipeline

```text
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Train/Test Split
      │
      ▼
Random Forest Classifier
      │
      ▼
Prediction
      │
      ▼
Streamlit Dashboard
```

---

# 📊 Workflow

### 1️⃣ Data Cleaning

- Remove empty rows
- Handle encoding issues
- Fill missing numerical values using Median
- Fill missing categorical values with Unknown

---

### 2️⃣ Feature Engineering

- Label Encoding
- Data transformation
- Feature preparation

---

### 3️⃣ Model Training

Model Used:

- Random Forest Classifier

Outputs:

- Trained model (.pkl)
- Accuracy score
- Feature Importance

---

### 4️⃣ Prediction Dashboard

The Streamlit application allows users to:

- Input team statistics
- Modify prediction parameters
- Predict Sweep / No Sweep
- View prediction instantly

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/aqx-sports-analytics.git

cd aqx-sports-analytics
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Launch Streamlit

```bash
streamlit run src/app.py
```

The application will be available at

```
http://localhost:8501
```

---

# 🔄 Retrain the Model

Generate processed dataset

```bash
python -m src.data_processing.features
```

Train Random Forest

```bash
python -m src.model.train
```

The trained model will be saved inside:

```text
src/model/weights/
```

---

# 📂 Project Structure

```text
aqx-sports-analytics
│
├── data
│   ├── raw
│   └── processed
│
├── notebooks
│
├── src
│   ├── data_processing
│   │      ├── cleaner.py
│   │      └── features.py
│   │
│   ├── model
│   │      ├── train.py
│   │      └── weights
│   │
│   ├── app.py
│   └── config.py
│
├── requirements.txt
└── README.md
```

---

# 🛠 Tech Stack

| Category | Technology |
|-----------|------------|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-Learn |
| Visualization | Streamlit |
| Model | Random Forest Classifier |

---

# 📈 Future Improvements

- XGBoost implementation
- LightGBM support
- SHAP Explainability
- Model comparison dashboard
- Live NBA API integration
- Team performance visualization
- Auto model retraining

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a feature branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

<div align="center">

### ⭐ If you found this project useful, don't forget to Star the repository!

Made with ❤️ using Python & Machine Learning

</div>