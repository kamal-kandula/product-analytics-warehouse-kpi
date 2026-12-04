# Product Analytics KPI Platform

A product-event aggregation core that calculates active users, sessions, converting users, conversion rate, revenue, and event counts from supplied event records.

## Implemented

- Validate event names and non-negative revenue.
- Count distinct users and sessions.
- Count converting users once per user, based on purchase/conversion events.
- Calculate conversion rate and revenue.
- Expose aggregation through FastAPI with HTTP contract tests.

BigQuery, dbt models, GA4 ingestion, and production warehouse deployment are not implemented. This repository is a deterministic analytics core and API.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

## Run the API

```bash
uvicorn product_analytics_warehouse_kpi.api:app --reload
```

Open http://127.0.0.1:8000/docs.

## Metric definitions

An active user is any distinct non-empty user_id in the supplied records. A session is a distinct non-empty session_id. A converting user is a distinct user with at least one purchase or conversion event. Revenue is summed only from purchase/conversion events. Confirm these definitions against the product's analytics contract before comparing with GA4 or a warehouse.

## Limitations

The current core does not deduplicate repeated event deliveries, calculate retention or funnels, or persist data. Example data is synthetic.

## License

MIT