FROM python:3.10

WORKDIR /app

COPY ./sql_demo.py .
RUN pip install mysql-connector-python

CMD ["python", "sql_demo.py"]
