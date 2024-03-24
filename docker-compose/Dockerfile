FROM python:3.12-slim as builder

ENV PYTHONUNBUFFERED=1 \
    APP_HOME=/joinup-code-test-builder/ \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    POETRY_NO_INTERACTION=1 \
    POETRY_HOME="/opt/poetry" \
    PATH="/opt/poetry/bin:$PATH"

RUN apt-get update && \
    apt-get install -y curl git openssl build-essential && \
    mkdir $APP_HOME && useradd -m -s $(which bash) python && \
    chown -R python $APP_HOME

WORKDIR $APP_HOME
COPY poetry.lock pyproject.toml $APP_HOME

RUN python3 -m pip install --upgrade pip && \
    python3 -m pip install poetry && \
    poetry export --without-hashes --only main --format=requirements.txt > requirements.txt

FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    APP_HOME=/joinup-code-test/ \
    PIP_NO_CACHE_DIR=off \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    PIP_DEFAULT_TIMEOUT=100 \
    POETRY_NO_INTERACTION=1 \
    POETRY_HOME="/opt/poetry" \
    PATH="/opt/poetry/bin:$PATH"

WORKDIR $APP_HOME

COPY --from=builder /joinup-code-test-builder/requirements.txt $APP_HOME

RUN apt-get update && \
    apt-get install -y build-essential && \
    useradd -m -s $(which bash) python && \
    chown -R python $APP_HOME

USER python

RUN python3 -m pip install --no-cache-dir -r requirements.txt

COPY docker-compose/0-init-local-env.sh /home
ADD . $APP_HOME

EXPOSE 8000

ENTRYPOINT ["bash", "/home/0-init-local-env.sh"]
