# Iris Batch Prediction Pipeline

Automated batch prediction pipeline for Iris species classification using SQLite, a pre-trained `RandomForestClassifier` model (`model.joblib`), and a periodic Python scheduler.

## Project Structure
- `init_db.py` — creates the SQLite database (`iris.db`) with `input_data` and `predictions` tables and inserts initial sample records
- `batch_predict.py` — reads unprocessed records from `input_data`, runs batch inference using `model.joblib`, and writes results with timestamps into `predictions`
- `scheduler.py` — runs the batch prediction pipeline automatically every 5 minutes
- `model.joblib` — trained scikit-learn classification model
- `requirements.txt` — Python dependencies

## Setup & Usage
1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1