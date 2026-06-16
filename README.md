# RCAIE Final Project: Diabetes Prediction System

This repository contains the final project for RCAIE. It is a diabetes prediction system built with Python and machine learning. The project includes data loading, preprocessing, model training, evaluation, report generation, and a graphical user interface for real-time prediction.

## Project Overview

- `main.py`: trains multiple classification models, evaluates them, selects the best model, saves the best model to `models/champion_model.pkl`, and generates a PDF report.
- `src/`: contains core data science modules.
- `Dataset/`: contains the diabetes dataset used for training and evaluation.
- `GUI/app.py`: runs the GUI application for predicting diabetes risk using the saved model.
- `reports/pdf_builder.py`: creates the PDF report summarizing model evaluation results.
- `visualization/`: contains helper code for saving plots.

## Requirements

Install the required packages with:

```bash
python -m pip install -r requirements.txt
```

## Setup

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Ensure the dataset is available at `Dataset/diabetes_prediction_dataset.csv`.

## Usage

### Train models and generate report

```bash
python main.py
```

This will:
- load the diabetes dataset
- preprocess numeric and categorical features
- train multiple classifiers
- evaluate each model
- select the best model by accuracy
- save the best model to `models/champion_model.pkl`
- generate a PDF report at `reports/report.pdf`

### Run the GUI prediction app

After training, start the GUI with:

```bash
python GUI/app.py
```

Enter values for age, BMI, blood glucose level, heart disease indicator, and smoking history to see the predicted diabetes probability.

## Project Structure

```
.
├── Dataset/
│   └── diabetes_prediction_dataset.csv
├── GUI/
│   └── app.py
├── models/
│   └── champion_model.pkl
├── reports/
│   └── pdf_builder.py
├── src/
│   ├── data_loader.py
│   ├── evaluate_models.py
│   ├── preprocess.py
│   ├── select_model.py
│   ├── train_models.py
│   └── predict.py
├── visualization/
│   └── plots.py
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

## Notes

- `reports/report.pdf` and `models/champion_model.pkl` are generated files and should not be committed to version control.
- If the GUI cannot load the model, run `python main.py` first to generate the saved model.

## License

This project is developed for the RCAIE final project.
