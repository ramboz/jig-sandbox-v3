---
status: done
---

# 001-01 camel_to_snake function

## Acceptance Criteria

1. `from textkit import camel_to_snake` works and `camel_to_snake` is in `textkit.__all__`.
2. `camel_to_snake("camelCase")` returns `"camel_case"`; `"PascalCase"` returns `"pascal_case"`.
3. An acronym run is one word: `"HTTPServerError"` returns `"http_server_error"`,
   `"getHTTPResponse"` returns `"get_http_response"`.
4. A trailing acronym is one word: `"userID"` returns `"user_id"`.
5. Input that is already lowercase or snake_case is unchanged: `"simple"` returns
   `"simple"`, `"already_snake"` returns `"already_snake"`.
6. An empty string returns an empty string.
