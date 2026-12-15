FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY SCCM4910_Coursework_Student_Pack/coursework/data ./data/
CMD ["python", "batch_runner.py", "data/normal.csv", "output.csv"]
CMD ["python", "batch_runner.py", "data/mixed.csv", "output2.csv"]
