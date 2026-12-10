---
status: ready
---

# camel_to_snake

textkit gets `camel_to_snake(name)`, importable as `from textkit import camel_to_snake`.
It converts a camelCase or PascalCase identifier to snake_case: everything lowercased,
an underscore at each word boundary. A run of capitals (an acronym) is one word; when
lowercase letters follow the run, its last capital starts the next word.

## Scope

- The function and its export from `textkit`.

## Non-goals

- Converting from other cases (kebab, spaces) or to other cases.
- Changing existing functions.

## Slices

- 001-01 `camel_to_snake` function
