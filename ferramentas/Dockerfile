FROM python:3.11-slim

# versoes TRAVADAS: a conferencia e os testes dao o mesmo resultado em qualquer maquina
RUN pip install --no-cache-dir \
      pandas==2.2.2 \
      SQLAlchemy==2.0.30 \
      psycopg2-binary==2.9.9 \
      PyYAML==6.0.1 \
      pytest==8.2.0 \
 && apt-get update && apt-get install -y --no-install-recommends postgresql-client curl \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
