# PULSE — Feedback Intelligence Studio

[![Watch the demo](media/poster.jpg)](media/demo.mp4)

▶ **[Watch the demo video](media/demo.mp4)**


Day 13 of the 60-Day End-of-Year Project Marathon.

A premium, editorial-style Streamlit app for text sentiment classification using a **Multinomial Naive Bayes classifier implemented from scratch with NumPy**. No SciPy, scikit-learn, API key, or external dataset is required.

## Features

- Text Studio: single feedback classification and probability distribution
- Batch Analyzer: upload CSV, choose text column, classify up to 5,000 rows and export results
- Model Diagnostics: held-out accuracy, confusion matrix, and distinctive vocabulary
- Methodology: transparent algorithm and limitations
- Built-in demo dataset

## Quick start (Windows PowerShell)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt --timeout 600 --retries 10
streamlit run app.py
```

If activation is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Test

1. Open Text Studio and select a sample sentence.
2. Open Batch Analyzer and use the built-in 30-row sample.
3. Download the CSV output.
4. Review the confusion matrix in Model Diagnostics.

## Model notes

The dataset consists of 90 hand-written synthetic feedback examples: 30 positive, 30 neutral, and 30 negative. A stratified seeded split puts 72 into training and 18 into evaluation. Naive Bayes uses bag-of-words counts, class priors and Laplace-smoothed likelihoods. Probabilities are **not calibrated** and predictions may be unreliable outside the toy dataset. The application does not use a pretrained transformer or external AI model.
