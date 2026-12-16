# straits.sdp

Repo for ServiceDesk Plus On-Demand (SDPOD) deployment.

## Facility Service Portal

Located in `facility-service-portal/`:

- `facility-portal-sdpod.html` — Optimized, SDPOD allowlist-compliant Requester Home Page HTML & CSS ready to paste into ServiceDesk Plus On-Demand.
- `facility-portal-preview.html` — Standalone local browser preview with the Facility Service Portal wallpaper and click-action modal test.
- `facility-wallpaper.jpg` — Straits Orthopaedics Facility Service Portal hero wallpaper.

### Local Preview

```bash
cd facility-service-portal
python -m http.server 8088
```

Then open `http://127.0.0.1:8088/facility-portal-preview.html`.
