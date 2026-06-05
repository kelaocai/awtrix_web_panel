# Web Panel Guide

`awtrix_web_panel_offline.html` is the browser control panel for AWTRIX 3.

It can be opened directly from the filesystem and supports two connection modes:

- HTTP mode for local network control.
- MQTT mode for remote control through a WebSocket MQTT broker.

## Open the Panel

Open this file in a browser:

```text
web_panel/awtrix_web_panel_offline.html
```

The first load requires internet access because Vue and MQTT.js are loaded from
public CDNs with fallback sources.

## HTTP Mode

Use HTTP mode when your computer and AWTRIX device are on the same LAN.

1. Select HTTP mode.
2. Enter the device URL, for example `http://192.168.1.4`.
3. Click refresh settings to read the current device configuration.

HTTP mode can read current settings and is usually the fastest option.

## MQTT Mode

Use MQTT mode when the panel needs to control a device through a self-hosted MQTT
broker.

1. Select MQTT mode.
2. Enter the WebSocket broker URL, for example `ws://your-server.example.com:9001`.
3. Enter the MQTT username and password from your `mqtt/.env`.
4. Enter the topic prefix configured on your AWTRIX device, usually `awtrix`.
5. Click connect.

MQTT mode publishes commands only. It does not read current device settings.

## Controls

- Custom text, color, icon, repeat, hold, and duration.
- Quick presets for common clock and app layouts.
- Brightness and time mode settings.
- Built-in app toggles for time, date, temperature, humidity, and battery.
- Device reboot command.

## Troubleshooting

If the page reports `Vue is not defined`, the browser could not load the CDN
dependencies. Check network access and reload the page.

If HTTP mode fails, verify the device URL and confirm the browser is on the same
network as the AWTRIX device.

If MQTT mode fails, verify the broker URL uses `ws://` or `wss://`, the WebSocket
port is open, and the username, password, and topic prefix match your deployment.
