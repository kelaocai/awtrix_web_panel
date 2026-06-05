# Security Policy

## Supported Versions

Security fixes target the latest version on the default branch.

## Reporting a Vulnerability

Please do not open a public issue for secrets, authentication bypasses, or
remote-control vulnerabilities.

Report security concerns privately to the repository maintainer. If the
repository does not list a contact address yet, open a public issue with a short
request for a private security contact, without including exploit details.

## Deployment Guidance

- Change all placeholder credentials before deployment.
- Keep `.env`, `config.json`, and `mqtt/mosquitto/config/passwd` out of git.
- Prefer TLS for public MQTT WebSocket access.
- Set `API_KEY` when the HTTP API is reachable outside a trusted network.
- Restrict exposed ports with firewall rules whenever possible.
