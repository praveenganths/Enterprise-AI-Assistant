FROM golang:1.24-bookworm AS build

ARG MINIO_RELEASE=RELEASE.2024-12-18T13-15-44Z

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates git \
    && git clone --depth 1 --branch "${MINIO_RELEASE}" \
        https://github.com/minio/minio.git /src/minio \
    && cd /src/minio \
    && go build -trimpath -o /out/minio .

FROM debian:bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /data \
    && useradd --home-dir /data --shell /sbin/nologin --user-group minio \
    && chown -R minio:minio /data

COPY --from=build /out/minio /usr/local/bin/minio

USER minio

WORKDIR /data

EXPOSE 9000 9001

ENTRYPOINT ["minio"]
