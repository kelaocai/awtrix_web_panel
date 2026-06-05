# Cloud Firewall Port Reference

This note describes the ports commonly needed when deploying the MQTT stack on a
cloud server. It is not specific to one account, region, or instance.

## Required Ports

| Service | Port | Protocol | When to expose |
| --- | ---: | --- | --- |
| MQTT | 1883 | TCP | AWTRIX device connects directly to the broker |
| MQTT over WebSocket | 9001 | TCP | Browser web panel connects to MQTT mode |
| HTTP API | 8000 | TCP | External systems call the FastAPI bridge |

## Recommended Exposure

- Keep ports closed unless you need remote access.
- Prefer IP allowlists over `0.0.0.0/0`.
- Use TLS termination and `wss://` for browser MQTT access on public networks.
- Set `API_KEY` before exposing port `8000`.
- Consider exposing only `443` through a reverse proxy instead of opening
  raw service ports directly.

## Example Checks

From a trusted client:

```bash
nc -zv your-server.example.com 1883
nc -zv your-server.example.com 9001
curl -I http://your-server.example.com:8000/health
```

From the server:

```bash
docker compose ps
docker compose logs mosquitto
docker compose logs awtrix-api
```

## AWTRIX Device Settings

Configure the device MQTT settings to match your deployment:

```text
Broker host: your server host or IP
Broker port: 1883
Username: value from MQTT_USERNAME
Password: value from MQTT_PASSWORD
Prefix: value from AWTRIX_TOPIC_PREFIX, usually awtrix
```

## Related Docs

- [MQTT authentication](MQTT-AUTH.md)
- [MQTT deployment guide](../docs/MQTT_SETUP.md)
