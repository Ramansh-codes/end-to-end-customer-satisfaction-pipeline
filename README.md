# End-to-End Customer Satisfaction Pipeline with ZenML

A production-ready machine learning pipeline that predicts customer satisfaction scores (1–5) for e-commerce orders using ZenML, MLflow, and LightGBM — with a Streamlit frontend for live inference.

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Pipeline Overview](#pipeline-overview)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Setup & Installation](#setup--installation)
- [Running the Project](#running-the-project)
- [Streamlit App](#streamlit-app)
- [Features](#features)
- [Model Performance](#model-performance)
- [Known Limitations](#known-limitations)

---

## Problem Statement

Given an e-commerce order's features (payment method, price, freight value, product dimensions, etc.), predict the customer satisfaction score on a scale of 1 to 5. The pipeline is fully automated — from data ingestion to model deployment — using ZenML for orchestration and MLflow for experiment tracking.

---

## Pipeline Overview

The project contains two pipelines:

**1. Continuous Deployment Pipeline**
```
ingest_data → clean_data → train_model → evaluation → deployment_trigger → mlflow_model_deployer_step
```

**2. Inference Pipeline**
```
dynamic_importer → prediction_service_loader → predictor
```

> **Note for Windows users:** MLflow's daemon-based serving is not supported on Windows. Use the included `serve_model.py` Flask server instead (see [Running the Project](#running-the-project)).

---

## Project Structure

```
customer_satisfaction/
├── Pipeline/
│   ├── DeploymentPipeline.py       # Deployment & inference pipeline definitions
│   └── TrainingPipeline.py         # Training pipeline definition
├── Steps/
│   ├── config.py                   # Model config classes
│   ├── DataPre.py                  # clean_data step
│   ├── evaluation.py               # evaluation step
│   ├── Ingest_data.py              # ingest_data step
│   └── ModelTrain.py               # train_model step
├── src/
│   ├── ModelCleaning.py            # Data preprocessing & splitting strategies
│   ├── ModelDevelopment.py         # Model training strategies
│   └── ModelEvaluation.py          # MSE, RMSE, R2Score classes
├── Materializer/
│   └── CustomeMaterializer.py      # Custom ZenML materializer for DataFrames & models
├── data/
│   └── olist_customers_dataset.csv # Dataset (115,609 rows, 33 columns)
├── RunDeployment.py                # CLI entry point for deploy/predict
├── RunPipeline.py                  # CLI entry point for training pipeline
├── serve_model.py                  # Flask model server (Windows alternative to MLflow daemon)
├── StremLit.py                     # Streamlit frontend app
└── requirements.txt
```

---

## Requirements

- Python 3.9 (3.11 recommended for future use)
- Windows 10/11 or Linux/macOS
- ~4GB RAM minimum
- Git

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/customer-satisfaction.git
cd customer-satisfaction
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv venv1
.\venv1\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
python -m venv venv1
source venv1/bin/activate
```

### 3. Install dependencies

> **Important:** Install NumPy first to avoid binary incompatibility with CatBoost.

```bash
pip install numpy==1.23.5
pip install -r requirements.txt
```

### 4. Set up ZenML stack

```bash
zenml clean
zenml experiment-tracker register mlflow_tracker --flavor=mlflow
zenml model-deployer register mlflow --flavor=mlflow
zenml stack register mlflow_stack -a default -o default -d mlflow -e mlflow_tracker
zenml stack set mlflow_stack
zenml integration install mlflow -y
```

---

## Running the Project

### Step 1 — Train and deploy the model

```bash
python RunDeployment.py --config deploy --min-accuracy 0.0
```

This runs the full pipeline: ingestion → cleaning → training → evaluation → deployment.

### Step 2 — Start the model server

> **Windows users:** MLflow daemon serving is not supported on Windows. Use the Flask server instead.

**Windows:**
```powershell
python serve_model.py
```

**Linux/macOS:**
```bash
python RunDeployment.py --config predict
```

The server will start at `http://127.0.0.1:5001`. Keep this terminal open.

### Step 3 — Launch the Streamlit app

Open a new terminal window:

```bash
streamlit run StremLit.py
```

Navigate to `http://localhost:8501` in your browser.

---

## Streamlit App

The app allows you to:

- Input order features using sliders and number inputs
- Click **Predict** to get a customer satisfaction score (0–5)
- Click **Results** to view a comparison of model performances

---

## Features

The model uses the following input features:

| Feature | Description |
|---|---|
| Payment Sequential | Payment sequence number for split payments |
| Payment Installments | Number of installments chosen |
| Payment Value | Total amount paid |
| Price | Product price |
| Freight Value | Shipping cost |
| Product Name Length | Character length of product name |
| Product Description Length | Character length of product description |
| Product Photos Quantity | Number of product photos |
| Product Weight (g) | Product weight in grams |
| Product Length (cm) | Product length in centimeters |
| Product Height (cm) | Product height in centimeters |
| Product Width (cm) | Product width in centimeters |

---

## Model Performance

| Model | MSE | RMSE |
|---|---|---|
| LightGBM | 1.804 | 1.343 |
| XGBoost | 1.781 | 1.335 |

Experiments are tracked with MLflow. To view the experiment dashboard:

```bash
mlflow ui --backend-store-uri "file:PATH_TO_YOUR_ZENML_LOCAL_STORE/mlruns"
```

---

## Known Limitations

- **Python 3.9 is end-of-life.** Upgrading to Python 3.11 is recommended.
- **Windows daemon limitation:** ZenML's MLflow model deployer uses background daemon processes which are not supported on Windows. The included `serve_model.py` Flask server is the workaround.
- **Low R² score (0.083):** The current feature set has limited predictive power for customer satisfaction. Feature engineering improvements are recommended for future work.
- **ZenML version:** This project uses ZenML 0.90.0. Newer versions may have breaking API changes.