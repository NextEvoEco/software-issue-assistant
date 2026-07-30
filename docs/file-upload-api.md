# File Upload API

## Endpoints

- `POST /api/files` — multipart upload (`files` field), max 5 files, 20 MB each
- `GET /api/files` — paginated list with `search`, `fileType`, `documentType`, `startDate`, `endDate`
- `GET /api/files/{id}/status` — SSE stream for processing stages
- `GET /api/files/{id}/segments` — Software Issue segments for a ready file

## Processing stages

`upload` → `parsing` → `indexing` → `ready` or `error`

## Local validation

```bash
cd src/backend
pytest
python scripts/validate_file_feature_local.py
```

```bash
cd src/frontend
npm test
npm run build
```
