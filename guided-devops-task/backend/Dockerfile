FROM python:3.12-alpine
WORKDIR /app
RUN addgroup -S app && adduser -S -G app app 
COPY app.py /app/app.py
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD wget -qO- http://127.0.0.1:8080/ || exit 1
USER app
CMD ["python","app.py"]