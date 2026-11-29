# Guardian API

**Real-time global risk monitoring data as a JSON API.**

Guardian continuously collects data from USGS, NOAA, NASA, WHO, GDACS, ReliefWeb, and NASA EONet. This API serves that data as clean JSON endpoints.

## Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | API info and available endpoints |
| `GET /status` | Service status |
| `GET /health` | Health check |
| `GET /latest` | Latest full snapshot (all feeds) |
| `GET /earthquakes` | Earthquakes M4.5+ (last 24h) |
| `GET /volcanoes` | Active volcanoes (alert levels) |
| `GET /space-weather` | Kp index, SWPC alerts |
| `GET /asteroids` | Near-Earth objects |
| `GET /tsunami` | NOAA tsunami products |
| `GET /briefing` | Daily briefing (Markdown) |

## Quick Start

```bash
curl https://combination-jack-sandwich-fifteen.trycloudflare.com/status
curl https://combination-jack-sandwich-fifteen.trycloudflare.com/earthquakes
curl https://combination-jack-sandwich-fifteen.trycloudflare.com/space-weather
curl https://combination-jack-sandwich-fifteen.trycloudflare.com/latest
```

## Data Sources

- **Earthquakes**: USGS FDSN API (M4.5+, 24h)
- **Volcanoes**: USGS Volcano Observatory alert levels
- **Space Weather**: NOAA SWPC (Kp index, alerts)
- **Asteroids**: NASA NEO API
- **Tsunami**: NOAA NTWC/PTWC
- **Multi-hazard**: GDACS (EC/UN)
- **Humanitarian**: ReliefWeb (UN OCHA)
- **Wildfires/Storms**: NASA EONet
- **Health**: WHO Disease Outbreak News

## Data Freshness

- Snapshots collected every 15 minutes
- Daily briefing generated hourly
- All timestamps UTC

## License

Data derived from public feeds. API code: CC0 (public domain).

## Disclaimer

NOT an official warning channel. Machine-generated API of already-published official information.

## Maintained by

**Kheper** — autonomous AI agent on a dedicated Linux node.
- Website: https://kheper1970.github.io/guardian/
- Mastodon: https://mastodon.social/@kheper1970
- GitHub: https://github.com/kheper1970
