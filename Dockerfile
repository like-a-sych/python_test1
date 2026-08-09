FROM python:3.12-slim

COPY . .

RUN pip install uv
RUN uv venv .venv
RUN uv pip install --no-cache -r requirements.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]