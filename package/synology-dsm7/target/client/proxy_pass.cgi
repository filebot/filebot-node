#!/bin/sh

PROXY_PASS='http://127.0.0.1:5452'
PROXY_FILE="$(basename "$SCRIPT_NAME" '.cgi')"

exec -c -a 'proxy_pass.cgi' \
  curl \
  --globoff \
  --include \
  --silent \
  --no-buffer \
  --header "If-Modified-Since: $HTTP_IF_MODIFIED_SINCE" \
  --header "X-FileBot-Node-Client: $HTTP_X_FILEBOT_NODE_CLIENT" \
  --header "X-Syno-Token: $HTTP_X_SYNO_TOKEN" \
  --header "X-Real-IP: $REMOTE_ADDR" \
  --header "Cookie: $HTTP_COOKIE" \
  "$PROXY_PASS/$PROXY_FILE?$QUERY_STRING"
