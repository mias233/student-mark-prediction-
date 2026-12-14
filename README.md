# Student Pass Predictor

A lightweight AI prediction application that predicts whether a student is likely to pass based on study hours (`>= 5`: `Pass`, `> 1` and `< 5`: `Needs Improvement`, `<= 1`: `Probability of Failing`), exposed via a FastAPI backend, a Streamlit web interface, and a Docker container.

## Project Structure

- `predictor.py` — Core prediction function (`predict_pass`)
- `main.py` — FastAPI application exposing `POST /predict`
- `streamlit_app.py` — Streamlit UI with number input, Predict button, and API result display
- `Dockerfile` — Containerizes the FastAPI service on port `8000`
- `requirements.txt` — Python dependencies
- `test_app.py` — Unit and API tests

## Run Locally

1. Create and activate a virtual environment, then install dependencies:

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # Linux/macOS:
   source .venv/bin/activate

   pip install -r requirements.txt
   ```

2. Start the FastAPI service:

   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

3. Start the Streamlit web interface (in a second terminal):

   ```bash
   streamlit run streamlit_app.py
   ```

## Example API Request

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"study_hours": 6}'
```

Response:

```json
{
  "study_hours": 6.0,
  "prediction": "Pass"
}
```

## Run with Docker

```bash
docker build -t student-pass-predictor .
docker run -p 8000:8000 student-pass-predictor
```
