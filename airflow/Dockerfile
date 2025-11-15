FROM apache/airflow:2.8.4-python3.8

COPY requirements-airflow.txt /opt/airflow/requirements-airflow.txt

USER airflow

RUN python -m pip install --upgrade pip \
 && python -m pip install --user --no-cache-dir -r /opt/airflow/requirements-airflow.txt

ENV PATH="/home/airflow/.local/bin:${PATH}"

USER airflow
