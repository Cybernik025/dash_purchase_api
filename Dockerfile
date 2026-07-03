FROM python:3.14
EXPOSE 8080
WORKDIR /app
ENV FLASK_APP=app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["sh", "-c", "flask run --host=0.0.0.0 --port=${PORT:-8080}"]