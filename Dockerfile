FROM docker.io/library/python:3.11-slim
WORKDIR /app
COPY calculator.py .
COPY batch_calculator.py .
COPY batch_runner.py .
COPY SCCM4910_Coursework_Student_Pack/coursework/data ./data/
COPY expected1.csv .
COPY expected2.csv .
COPY csvComparer.py .
CMD ["sh", "-c", "python batch_runner.py data/normal.csv output.csv && python batch_runner.py data/mixed.csv output2.csv && python csvComparer.py"]
