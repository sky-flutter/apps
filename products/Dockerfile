FROM python:3.11-alpine

WORKDIR /app

ENV POETRY_VIRTUALENVS_CREATE=0 \
    POETRY_NO_INTERACTION=1

RUN pip3 install poetry==1.8

COPY pyproject.toml poetry.lock* /app/

RUN pip install --upgrade pip setuptools wheel

RUN poetry lock --no-update

RUN poetry install --no-dev --no-root

COPY . .

EXPOSE 3001

CMD [ "python", "src/app.py" ]
