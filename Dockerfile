FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /opt/nightglass
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir . && \
    addgroup --system --gid 65532 nightglass && \
    adduser --system --uid 65532 --ingroup nightglass nightglass

USER 65532:65532
ENTRYPOINT ["nightglass"]
CMD ["doctor"]
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD ["nightglass", "doctor"]

