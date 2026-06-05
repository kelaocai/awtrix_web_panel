# Contributing

Thanks for your interest in improving `awtrix_web_panel`.

## Before You Start

- Open an issue for larger changes so the approach can be discussed first.
- Keep changes focused. Avoid unrelated formatting or refactors in the same PR.
- Do not commit private device addresses, `.env` files, MQTT password files, API
  keys, or personal deployment notes.

## Development Checks

Run the lightweight checks before opening a pull request:

```bash
bash -n mqtt/*.sh
cd mqtt
docker compose config
cd api
python -m py_compile main.py mqtt_client.py config.py
```

## Pull Requests

Please include:

- What changed and why.
- How you tested it.
- Any compatibility or deployment notes.

By contributing, you agree that your contributions will be licensed under the
MIT License.
