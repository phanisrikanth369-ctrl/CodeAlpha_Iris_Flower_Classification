# 🌸 Iris Flower Classification

A Machine Learning project that predicts Iris flower species using four flower measurements and a K-Nearest Neighbors (KNN) classification model.

## 🚀 Live Application

[Open Iris Flower Prediction App](https://codealphairisflowerclassification-356gqfvvj9fgnn5jtluuaa.streamlit.app/)

## 📌 Project Overview

This project classifies Iris flowers into three species based on their physical measurements:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

The project demonstrates a machine learning workflow, from data exploration and preprocessing to model training, evaluation, and deployment through Streamlit.

## 📊 Dataset

The project uses the Iris dataset available through Scikit-learn.

The dataset contains 150 samples, four numerical input features, and three species classes.

| Feature | Description |
|---|---|
| Sepal Length | Length of the sepal in cm |
| Sepal Width | Width of the sepal in cm |
| Petal Length | Length of the petal in cm |
| Petal Width | Width of the petal in cm |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib
- Google Colab

## 🔄 Project Workflow

1. Load the Iris dataset.
2. Explore and understand the dataset.
3. Perform exploratory data analysis (EDA).
4. Check missing values and duplicate records.
5. Separate features and target labels.
6. Split the dataset into training and testing sets.
7. Standardize features using StandardScaler.
8. Train a K-Nearest Neighbors (KNN) classification model.
9. Evaluate the model using classification metrics and a confusion matrix.
10. Save the trained model using Joblib.
11. Build an interactive Streamlit application.
12. Deploy the application using Streamlit Community Cloud.

## 🤖 Machine Learning Model

**Algorithm:** K-Nearest Neighbors (KNN)

The model uses feature scaling through StandardScaler before classification.

The trained pipeline is saved as:

`iris_knn_model.pkl`

## 🌐 Application Features

- Interactive flower measurement inputs.
- Prediction using the trained KNN model.
- Classification into Setosa, Versicolor, or Virginica.
- Real-time prediction through a Streamlit interface.

## 📁 Repository Structure

```text
CodeAlpha_Iris_Flower_Classification/
│
├── app.py
├── iris_knn_model.pkl
├── requirements.txt
└── README.md
```

## 💻 Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/phanisrikanth369-ctrl/CodeAlpha_Iris_Flower_Classification.git
```

### 2. Open the project folder

```bash
cd CodeAlpha_Iris_Flower_Classification
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

## 🧪 Application Testing

The deployed application was tested using representative measurements for all three Iris species:

- Setosa
- Versicolor
- Virginica

All three test predictions worked correctly during application testing.

## 🎓 Internship Project

This project was developed as part of the CodeAlpha Data Science Internship task.

## 👨‍💻 Author

**Phani Srikanth Lolla**

- GitHub: [phanisrikanth369-ctrl](https://github.com/phanisrikanth369-ctrl)
- LinkedIn: [Phani Srikanth](https://www.linkedin.com/in/phani-srikanth-337663242/)

---

*Built with Python, Machine Learning, and Streamlit.*
