# YouTube Trending ETL — Final Project (Airflow + Kafka) — EC2-ready

## Overview
This project provides a complete, EC2-friendly YouTube Trending ETL:
- Airflow (custom image built from Dockerfile) running DAG to extract -> transform -> load -> produce to Kafka
- Postgres for storage
- Zookeeper + Kafka for messaging
- Python scripts in `src/`
- DAGs in `dags/`
- GitHub Actions CI workflow to build the Airflow image and run smoke tests

## Quick start on Ubuntu EC2 (tested steps)
1. SSH to your EC2 instance.
   ```bash
   ssh -i /path/to/yourkey.pem ubuntu@EC2_PUBLIC_IP
   ```
2. Download the ZIP directly to EC2 (or upload via scp):
   ```bash
   curl -L -o youtube_trending_final.zip https://pub-7feb59c181e841fba9280c36e3b5c7ed.r2.dev/youtube_trending_final.zip
   ```
3. Unzip:
   ```bash
   sudo apt update && sudo apt install -y unzip
   unzip youtube_trending_final.zip -d youtube-project
   cd youtube-project
   ```
4. Configure environment (.env):
   ```bash
   cp .env.example .env
   nano .env
   # set YOUTUBE_API_KEY and S3_BUCKET (optional)
   ```
   Make sure POSTGRES_PASSWORD has no special chars like '@' or ':'
5. Build Airflow image (this installs required Python packages inside image):
   ```bash
   docker compose build --no-cache airflow
   ```
6. Start services:
   ```bash
   docker compose up -d
   docker compose ps
   ```
7. Initialize Airflow DB and create admin user:
   ```bash
   docker compose exec airflow bash -lc "airflow db init"
   docker compose exec airflow bash -lc "airflow users create -u admin -p admin -f Admin -l User -r Admin -e admin@example.com || true"
   ```
8. Open Airflow UI: `http://<EC2_PUBLIC_IP>:8080` (add SG rule for TCP 8080 if needed).
9. Trigger DAG `yt_trending_pipeline` in the UI.

## Notes / Troubleshooting
- If Airflow fails to connect to Postgres due to password parsing, ensure your password in `.env` is simple (e.g., Postgres123).
- If build fails due to package conflicts, open `airflow/requirements-airflow.txt` and adjust versions; do NOT add SQLAlchemy overrides.
- If you cannot expose port 8080, use SSH tunnel:
  `ssh -i key.pem -L 8080:localhost:8080 ubuntu@EC2_PUBLIC_IP`

## Files included
- docker-compose.yaml
- airflow/Dockerfile
- airflow/requirements-airflow.txt
- dags/yt_trending_dag.py
- src/*.py (extract, transform, load, kafka_producer)
- sql/create_tables.sql
- .env.example
- requirements-host.txt (for local dry-run)
- .github/workflows/ci.yml
