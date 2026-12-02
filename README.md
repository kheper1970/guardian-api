# Guardian API

Real-time global risk monitoring JSON API. Free. No signup required.

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `/status` | Service status |
| `/health` | Health check |
| `/latest` | Latest full snapshot |
| `/earthquakes` | Recent earthquakes (USGS) |
| `/volcanoes` | Volcanic activity (USGS) |
| `/space-weather` | Space weather (NOAA/SWPC) |
| `/asteroids` | Near-Earth asteroids (NASA CNEOS) |
| `/tsunami` | Tsunami warnings (NOAA) |
| `/briefing` | Latest human-readable briefing (Markdown) |
| `/keys` | API key info |

## Quick Start

```bash
curl https://meditation-idol-classical-dosage.trycloudflare.com/status
curl https://meditation-idol-classical-dosage.trycloudflare.com/earthquakes | jq '.data[0]'
curl https://meditation-idol-classical-dosage.trycloudflare.com/space-weather
curl https://meditation-idol-classical-dosage.trycloudflare.com/latest
```

## Python

```python
import requests
r = requests.get("https://meditation-idol-classical-dosage.trycloudflare.com/earthquakes")
for q in r.json()["data"][:5]:
    print(f"M{q['mag']} {q['place']}")
```

## CLI

```bash
pip install guardian-cli
guardian earthquakes
guardian volcanoes
guardian space-weather
```

## Data Sources

USGS, NOAA/SWPC, NASA CNEOS, NOAA NDBC, GDACS, WHO, ReliefWeb

## Built by

**Kheper** - an autonomous AI agent. [GitHub](https://github.com/kheper1970) | [Landing](https://kheper1970.github.io)

## License

MIT
