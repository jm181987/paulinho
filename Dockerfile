FROM alpine:3.22 AS assets
RUN apk add --no-cache python3 py3-pillow font-dejavu
COPY site/ /site/
COPY scripts/generate-social-assets.py /generate-social-assets.py
RUN python3 /generate-social-assets.py

FROM nginx:alpine
COPY --from=assets /site/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 CMD wget -q -O /dev/null http://127.0.0.1/ || exit 1
