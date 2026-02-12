# Accounting Fraud Detection

Overview

This project is a FastAPI-based machine learning service designed to detect fraudulent invoices in Odoo.

It uses an unsupervised machine learning algorithm (Isolation Forest) to analyze invoice data and identify anomalies that may indicate fraud.

How It Works

1- Data Extraction

Invoice data is extracted directly from Odoo ,then data is stored into Pandas dataframes.

I used (vendor behavior, invoice timing, amount deviation, etc) as a features extraction 

2️- Model Training

I used Isolation Forest, an unsupervised anomaly detection algorithm as data is unlabelled

The trained model is saved as a .pkl file.

3- Prediction Service (FastAPI)

A FastAPI endpoint receives invoice data.

The model computes:

Risk score (0–100)
Fraud flag (0 = normal, 1 = suspicious)


Technology Stack

Python

FastAPI

Pandas

Scikit-learn (Isolation Forest)

Odoo (ERP integration)

# Improvements

Add supervised learning if labeled fraud data becomes available

Add deep learning for advanced anomaly detection

Add NLP analysis on invoice descriptions

