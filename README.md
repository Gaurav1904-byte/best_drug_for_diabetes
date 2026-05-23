# Best Drug Detection for Diabetes

A machine learning-based project for predicting and recommending suitable drugs for diabetes patients using clinical and medical datasets. The project follows a modular pipeline architecture including data ingestion, preprocessing, model training, and evaluation.

---

## 📌 Project Overview

This project is designed to analyze diabetes-related medical data and build a predictive machine learning pipeline that helps identify effective drug recommendations or treatment patterns for diabetic patients.

The system uses structured datasets and applies preprocessing, feature engineering, and classification techniques to generate predictions with high efficiency.

---

## 🚀 Features

* Modular ML pipeline architecture
* Data ingestion and preprocessing
* Data transformation and feature engineering
* Model training and evaluation
* Logging and exception handling
* Train-test split automation
* Scalable project structure
* CSV dataset integration

---

## 🛠️ Tech Stack

* **Programming Language:** Python
* **Libraries Used:**

  * Pandas
  * NumPy
  * Scikit-learn
  * Matplotlib
  * Seaborn
  * Logging
  * Pickle

---

## 📂 Project Structure

```bash
best_drug_detection_for_diabetes/
│
├── artifacts/
│   ├── raw.csv
│   ├── train.csv
│   └── test.csv
│
├── data/
│   ├── medicine.csv
│   └── unified_diabetes_75k.csv
│
├── notebook/
│
├── src/
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   └── model_trainer.py
│   │
│   ├── pipeline/
│   │   ├── training_pipeline.py
│   │
│   ├── utils/
│   │   ├── exception.py
│   │   ├── logger.py
│   │   └── utility.py
│   │
│   └── __init__.py
│
├── logs.log
├── main.py
├── requirements.txt
└── setup.py
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/best_drug_detection_for_diabetes.git
```

### 2️⃣ Navigate to Project Directory

```bash
cd best_drug_detection_for_diabetes
```

### 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux/Mac

```bash
source venv/bin/activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Run the complete training pipeline using:

```bash
python main.py
```

---

## 📊 Machine Learning Workflow

1. Data Collection
2. Data Ingestion
3. Data Cleaning
4. Data Transformation
5. Feature Engineering
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Prediction Generation

---

## 📈 Possible Algorithms

The project can support:

* Logistic Regression
* Random Forest
* Decision Tree
* XGBoost
* Support Vector Machine

---

## 📋 Dataset Information

### Dataset Files

* `unified_diabetes_75k.csv`
* `medicine.csv`

### Example Features

* Gender
* Age
* BMI
* Glucose Level
* HbA1c
* Insulin
* Blood Pressure
* Medication Information

---

## 🧠 Future Improvements

* Deploy using Flask or FastAPI
* Add web dashboard
* Drug recommendation engine
* Model optimization and tuning
* Real-time patient prediction system
* Docker containerization

---

## 🪵 Logging & Exception Handling

The project includes:

* Centralized logging system
* Custom exception handling
* Error traceability
* Debug-friendly architecture

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---

## 📜 License

This project is developed for academic and educational purposes.

---

## 👨‍💻 Author

**Kumar Gaurav**

M.Sc (IT) Student
Machine Learning & Software Development Enthusiast
