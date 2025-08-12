# CSI Compliance API — v1.4.0

API FastAPI pour analyser des documents de contrôle, détecter les manquements au **Livre VI du CSI**, et **apprendre** des retours (pondération par **règles** et par **catégories**).

## Installation (local)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
bash scripts/post_install.sh
bash uvicorn_start.sh
# http://localhost:8080/docs
```

## Docker
```bash
docker build -t csi-api:1.4 .
docker run --rm -p 8080:8080 -e LOG_LEVEL=info csi-api:1.4
```

## Endpoints
- `GET /health`
- `POST /analyze/` (file upload + `export_pdf=true`)
- `POST /analyze/train` (feedback -> ajuste poids règle + catégorie)
- `GET /rules/` `POST /rules/` `PUT /rules/` `DELETE /rules/{id}`
- `GET /categories/weights` `PUT /categories/weights` `POST /categories/weights/reset`

## Catégories & Pondération
Chaque règle a un `category`. La confiance combine poids **règle** (70%) et **catégorie** (30%). Les poids évoluent via `/analyze/train` ou manuellement via `/categories/weights`.

## Formats pris en charge
`.pdf`, `.docx`, `.txt/.md/.log`

## Tests
```bash
pytest -q
```
