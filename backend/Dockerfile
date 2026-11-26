FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 WICK_CFD_HOST=0.0.0.0 WICK_CFD_PORT=8766
WORKDIR /app
COPY backend/server.py /app/server.py
RUN useradd --system --uid 10001 --no-create-home wickapi
USER 10001:10001
EXPOSE 8766
HEALTHCHECK --interval=20s --timeout=3s --start-period=5s --retries=3 \
  CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8766/health', timeout=2).read()"
CMD ["python", "/app/server.py"]
