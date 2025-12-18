FROM python:3.11-alpine

RUN apk add --no-cache gcc musl-dev libffi-dev

RUN pip install --no-cache-dir poetry

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false && poetry install --without dev --no-interaction --no-ansi

COPY file_analyzer/ ./file_analyzer/
COPY data.txt .

ENTRYPOINT ["python", "-m", "file_analyzer.file_analyzer"]
CMD ["--help"]
