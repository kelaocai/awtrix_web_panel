# MQTT Authentication Guide

This project does not commit a Mosquitto password file. Create credentials at
deployment time from `mqtt/.env`.

## Configure Credentials

```bash
cd mqtt
cp .env.template .env
```

Edit `.env`:

```dotenv
MQTT_USERNAME=awtrix
MQTT_PASSWORD=replace-with-a-strong-password
```

Start the broker and create the password file:

```bash
docker compose up -d mosquitto
./setup-auth.sh
docker compose restart mosquitto awtrix-api
```

`setup-auth.sh` writes `mosquitto/config/passwd`. That file is ignored by git and
must not be committed.

## Test Authentication

```bash
./test-auth.sh
```

The test script verifies that anonymous access and incorrect passwords are
rejected, then verifies that the configured credentials can publish.

## Manual Commands

Publish a test message:

```bash
docker exec awtrix-mosquitto mosquitto_pub \
  -h localhost \
  -p 1883 \
  -u "$MQTT_USERNAME" \
  -P "$MQTT_PASSWORD" \
  -t awtrix/notify \
  -m '{"text":"Hello"}'
```

Add or replace a user manually:

```bash
docker exec awtrix-mosquitto mosquitto_passwd \
  -b /mosquitto/config/passwd <username> <password>
docker compose restart mosquitto awtrix-api
```

## Security Notes

- Use a unique strong password.
- Do not publish MQTT credentials in examples, screenshots, logs, or issues.
- Prefer TLS termination and `wss://` for remote browser access.
- Restrict public MQTT ports with firewall rules where possible.
