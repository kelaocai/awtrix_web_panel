## Summary

- 

## Testing

- [ ] `bash -n mqtt/*.sh`
- [ ] `docker compose config` from `mqtt/`
- [ ] `python -m py_compile main.py mqtt_client.py config.py` from `mqtt/api/`
- [ ] Manual web panel check, if UI behavior changed

## Security Checklist

- [ ] No `.env`, `config.json`, password files, API keys, or private deployment details are committed.
- [ ] Public endpoints and credentials are documented with placeholders only.
