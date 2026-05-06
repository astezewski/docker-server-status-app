FROM python:3.12-alpine

WORKDIR /app/python

COPY python/server_check.py .
COPY python/servers.txt .

CMD sh -c "\
  while true; do \
    echo '<meta http-equiv=\"refresh\" content=\"10\"><pre>' > /app/html/index.html; \
    python /app/python/server_check.py >> /app/html/index.html; \
    echo '</pre>' >> /app/html/index.html; \
    sleep 10; \
  done \
"