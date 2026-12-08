# Progiwell Unraid Community Applications Templates

Unraid Community Applications (`ca.unraid.net`) XML templates maintained by [Progiwell](https://progiwell.com) (*pro-jee-well*).

## Included Templates

- **`templates/debrid-hub.xml`** — [Debrid Hub](https://progiwell.com/tools/debrid-hub/) (`ghcr.io/progiwell/debrid-hub:latest`)
  - Default WebUI port: `38415` (`http://[IP]:[PORT:8080]/settings`)
  - Downloads mount: `/mnt/user/data/downloads` → `/downloads` (TRaSH Guides layout for Sonarr/Radarr hardlinks)
  - Appdata mount: `/mnt/user/appdata/debrid-hub` → `/config`
  - Unraid permissions: `PUID=99`, `PGID=100`, `UMASK=002`

## Local Validation

```bash
python3 -m unittest discover -s tests -v
ruff check tests/
```

## Submitting to Unraid Community Applications (`ca.unraid.net`)

1. Ensure this repository is **public** at `https://github.com/progiwell/unraid-templates` with both `LICENSE` and `ca_profile.xml` at the root.
2. *(Optional / recommended by CA)* Create a dedicated support thread on `https://forums.unraid.net` under **Docker Containers** and update `<Support>` in `templates/debrid-hub.xml` if you prefer Unraid Forums over GitHub Issues (`https://github.com/progiwell/debrid-hub/issues`).
3. Visit `https://ca.unraid.net`, log in, start a **New Submission** with `https://github.com/progiwell/unraid-templates`, run **Validate and Scan**, fix any warnings flagged by the CA scanner, and submit for catalog indexing.
