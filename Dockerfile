

FROM python:3.14.4-slim 

WORKDIR /app 

COPY greet.py . 

CMD ["python3", "greet.py"]