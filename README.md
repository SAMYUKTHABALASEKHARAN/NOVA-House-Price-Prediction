# ✦ NOVA — House Price Prediction System

A machine learning application that predicts median house values using **Linear Regression**, built with Python and Streamlit.

## Overview

NOVA is an end-to-end machine learning project developed to explore how housing-related features can be used to estimate median house values.

The application takes property and neighbourhood-related information as input and generates a predicted median house value using a trained Linear Regression model.

## Features

- Predicts median house values using user-provided inputs.
- Uses a trained Linear Regression model.
- Interactive interface built with Streamlit.
- Saves and loads the trained model using Pickle.
- Displays prediction results in a simple interface.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- Google Colab
- Visual Studio Code

## Dataset

**California Housing Dataset** from Scikit-learn.

- Total records: 20,640
- Input features: 8
- Target variable: `MedHouseVal`
- No missing values in the dataset.

The target represents the median house value for California districts, measured in units of $100,000. It does not represent the sale price of an individual house.

## Machine Learning Model

**Algorithm:** Linear Regression

The dataset was divided into training and testing sets using an 80:20 split.

### Model Evaluation

| Metric | Result |
|---|---:|
| MAE | 0.5332 |
| MSE | 0.5559 |
| RMSE | 0.7456 |
| R² Score | 0.5758 |

The model achieved an R² score of approximately 57.58% on the test dataset.

## Project Structure

```text
NOVA-House-Price-Prediction/
│
├── nova.py
├── house_price_prediction.ipynb
├── house_price_model.pkl
├── model_columns.pkl
└── README.md
```

## Running the Application Locally

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/NOVA-House-Price-Prediction.git
```

**2. Navigate to the project directory**

```bash
cd NOVA-House-Price-Prediction
```

**3. Install the required libraries**

```bash
pip install streamlit pandas numpy scikit-learn
```

**4. Run the Streamlit application**

```bash
streamlit run nova.py
```

## Project Objective

The objective of NOVA is to apply machine learning concepts to a real-world dataset, understand the complete model development workflow, and build an interactive application that demonstrates the prediction process.

## Author

**Samyuktha Bala Sekaran**

B.E. Computer Science and Engineering (AI & ML)

---

*Built with Python, machine learning, and a little ✦ creativity.*
