# Static landing pages (ADR-0020 in attentionmatters-dev/fruehlux). Hugo builds every
# site under sites/<domain>/; nginx serves them by host name on port 8080.
# Base images are pinned by digest, Hugo by version and SHA-256 from its
# release checksum file. Runs as non-root on a read-only root file system
# (needs a writable /tmp).

FROM alpine:3.24@sha256:f59abe656b692d901e184be3445e084786602108599d2a51d229c0f5a48c71bf AS build
ARG HUGO_VERSION=0.152.2
ARG HUGO_SHA256=52b6eda6c00f4449d96f0cbfd7300e834c26179c4fe68e0510ef566db52dba04
RUN wget -q -O /tmp/hugo.tar.gz "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/hugo_${HUGO_VERSION}_linux-amd64.tar.gz" \
 && echo "${HUGO_SHA256}  /tmp/hugo.tar.gz" | sha256sum -c - \
 && tar -xzf /tmp/hugo.tar.gz -C /usr/local/bin hugo
WORKDIR /src
COPY themes themes
COPY sites sites
RUN for dir in sites/*/; do \
      site=$(basename "$dir"); \
      hugo --source "$dir" --minify --destination "/out/$site" || exit 1; \
    done

FROM nginxinc/nginx-unprivileged:1.29-alpine@sha256:0c79d56aee561a1d81c63f00eee5fb5fe29279560cdc55e91425133104c7fbe6
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /out /usr/share/nginx/sites
USER 101:101
EXPOSE 8080
