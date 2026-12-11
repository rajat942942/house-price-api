# House Price Regression API

A small Flask JSON API with a scikit-learn linear-regression baseline trained on checked-in synthetic examples. It is an educational example, not a valuation service or financial advice.

## Setup and run

Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
python app.py
```

```bash
curl -sS -X POST http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{"area_sqft":1200,"bedrooms":2,"age_years":10}'
```

`GET /health` reports service availability. `POST /predict` validates the numeric features and returns the model's estimated synthetic price in USD.

## Configuration and deployment

`APP_ENV` accepts `dev`, `sit`, `uat`, or `prod` and is reported in `/health`; it does not alter model behavior. Keep secrets in the deployment platform, never in source control. The Dockerfile is a local example; add a production WSGI server, authentication, monitoring, and security review before deployment.

## Data and AI-assisted disclosure

`data/houses.csv` contains hand-authored fictional properties, not scraped market data or actual valuations. The tiny training sample is not representative and no error metric or market performance is claimed. Initial code/docs were AI-assisted and reviewed against route tests; they validate request behavior only, not the model's suitability.

## License

MIT.
