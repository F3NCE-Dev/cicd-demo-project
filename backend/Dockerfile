FROM python:3.12.6-bookworm

ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --upgrade pip wheel "poetry==2.4.3"

RUN poetry config virtualenvs.create false

COPY pyproject.toml poetry.lock ./

RUN poetry install --with test

COPY . .

CMD ["python", "./run.py"]
