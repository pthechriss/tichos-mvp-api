# Tichos – Discounts MVP API

This project is a very first MVP for **Tichos**, a discount aggregation concept.
It exposes a small set of sample deals through a simple Python/Flask API.

## Endpoints

- `GET /deals` – returns all deals from `data/deals.json`
- `GET /deals/high` – returns only deals with `discount >= 30`

## Tech stack

- Python
- Flask
- JSON

## How to run

```bash
pip install -r requirements.txt
python app.py
