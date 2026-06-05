# awtrix_web_panel

[简体中文](README.zh-CN.md)

`awtrix_web_panel` is a local-first web control panel and optional MQTT bridge for
[AWTRIX 3](https://github.com/blueforcer/awtrix3) devices.

It provides a browser-based control panel for direct HTTP control on your LAN and
an MQTT-based path for remote control through a self-hosted Mosquitto broker and
FastAPI service.

## Screenshot and Quick Guide

The screenshot below is captured from the real web panel and annotated with the
main setup flow. The local device address shown in the example is
`http://192.168.2.183`.

![Annotated awtrix_web_panel screenshot](docs/assets/awtrix_web_panel_guide.png)

Quick flow:

1. Enter the AWTRIX device URL.
2. Keep HTTP mode for local LAN control, or switch to MQTT for remote control.
3. Type the message, choose color/icon/duration, then send it to the device.
4. Use presets and settings cards for common clock layouts and brightness.

## Features

- Browser control panel for AWTRIX 3 devices.
- HTTP mode for local network control.
- MQTT mode for remote control through WebSocket MQTT.
- Custom text, color, icon, repeat, hold, and duration controls.
- Common presets for clock and built-in app display settings.
- Docker Compose setup for Mosquitto and the HTTP API bridge.
- Optional API key authentication for the FastAPI service.

## Repository Layout

```text
awtrix_web_panel/
├── web_panel/
│   ├── awtrix_web_panel_offline.html
│   └── README.md
├── mqtt/
│   ├── docker-compose.yml
│   ├── .env.template
│   ├── setup-auth.sh
│   ├── test-auth.sh
│   ├── mosquitto/
│   │   ├── config/mosquitto.conf
│   │   ├── data/.gitkeep
│   │   └── log/.gitkeep
│   └── api/
│       ├── Dockerfile
│       ├── main.py
│       ├── mqtt_client.py
│       └── requirements.txt
├── docs/
└── config.json.template
```

## Quick Start: Web Panel

Open `web_panel/awtrix_web_panel_offline.html` in a browser.

For local network control:

1. Select HTTP mode.
2. Enter your AWTRIX device URL, for example `http://192.168.2.183`.
3. Refresh settings and use the controls.

For remote MQTT control:

1. Deploy the MQTT stack below.
2. Select MQTT mode in the web panel.
3. Enter your WebSocket broker URL, for example `ws://your-server.example.com:9001`.
4. Enter your MQTT username, password, and topic prefix.

## Quick Start: MQTT Stack

```bash
cd mqtt
cp .env.template .env
```

Edit `.env` and set:

- `MQTT_USERNAME`
- `MQTT_PASSWORD`
- `AWTRIX_TOPIC_PREFIX`
- `API_KEY` if you expose the HTTP API outside a trusted network

Start the services:

```bash
docker compose up -d
./setup-auth.sh
docker compose restart mosquitto awtrix-api
```

Check the API:

```bash
curl http://localhost:8000/health
```

Send a notification:

```bash
curl -X POST http://localhost:8000/notify \
  -H "Content-Type: application/json" \
  -H "X-Api-Key: your_api_key_if_configured" \
  -d '{
    "text": "Hello AWTRIX!",
    "color": "#00FF00",
    "icon": 1234
  }'
```

## Security Notes

- Do not commit `.env`, `config.json`, or `mqtt/mosquitto/config/passwd`.
- Change the placeholder MQTT password before running the stack.
- Use `wss://` and TLS termination for remote WebSocket MQTT access.
- Set `API_KEY` when exposing the FastAPI service outside a trusted network.
- Restrict firewall rules to known source IPs whenever possible.

## Documentation

- [中文说明](README.zh-CN.md)
- [Web panel guide](web_panel/README.md)
- [MQTT deployment guide](docs/MQTT_SETUP.md)
- [MQTT authentication guide](mqtt/MQTT-AUTH.md)

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md)
before submitting changes.

## License

MIT. See [LICENSE](LICENSE).
