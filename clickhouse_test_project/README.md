# ClickHouse Test Project

## Setup

```bash
docker-compose up -d
pip install -r requirements.txt
```

## Run ingestion

```bash
python app/load_data.py
```

## Init DB

```bash
clickhouse-client --multiquery < sql/init.sql
```

## DBT

```bash
cd dbt_project
dbt run
```
