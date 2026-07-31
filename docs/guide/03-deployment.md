# Deployment Guide

Running the system in development, staging, and production environments.

---

## Deployment Options

1. **Local Deployment** — Development machine with hot reload
2. **Container Deployment** — Docker Compose for reproducible environments
3. **Server Deployment** — Traditional process management (systemd, etc.)

---

## Local Development Deployment

Quickest way to run both services for development.

### Terminal 1 — Backend

```bash
cd src/backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Verify it's running:**

```bash
curl http://localhost:8000/api/health
```

Expected result:
```json
{"status": "healthy"}
```

### Terminal 2 — Frontend

```bash
cd src/frontend
npm install
npm run dev
```

**Verify it's running:**

Open [http://localhost:5173](http://localhost:5173) in your browser.

### Running Everything Together

Start in this order in separate terminals:

1. **Backend API** (Terminal 1) — `cd src/backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
   - Listens on `http://localhost:8000`
   - API docs at `http://localhost:8000/docs`
   - Reload on file change ✓

2. **Frontend SPA** (Terminal 2) — `cd src/frontend && npm run dev`
   - Listens on `http://localhost:5173`
   - Hot reload on file change ✓

---

## Container Deployment

**Status:** Not yet implemented. Docker Compose files can be added when needed.

---

## Server Deployment (Linux / systemd)

For small-scale production or staging on a single server.

### Prerequisites

- Ubuntu 20.04+ or equivalent Linux distribution
- `systemd` for process management
- `nginx` for reverse proxy
- Python 3.12+, Node.js 18+
- PostgreSQL (recommended over SQLite)

### 1. Clone Repository

```bash
git clone https://github.com/spark-tsai/software-issue-assistant.git /opt/sia
cd /opt/sia
```

### 2. Backend Setup

```bash
cd /opt/sia/src/backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env from template
cp .env.example .env

# Edit .env with production values
nano .env

# Verify installation
pytest tests/unit/ -q

# Run migrations
alembic upgrade head
```

### 3. Frontend Build

```bash
cd /opt/sia/src/frontend

# Install dependencies
npm install

# Build static assets
npm run build

# Output: dist/ directory ready to serve
```

### 4. systemd Service Files

**Backend service** — `/etc/systemd/system/sia-backend.service`

```ini
[Unit]
Description=Software Issue Assistant - Backend API
After=network.target postgresql.service

[Service]
Type=notify
User=www-data
WorkingDirectory=/opt/sia/src/backend
Environment="PATH=/opt/sia/src/backend/venv/bin"
ExecStart=/opt/sia/src/backend/venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl daemon-reload
sudo systemctl enable sia-backend
sudo systemctl start sia-backend
sudo systemctl status sia-backend
```

**Frontend service** — `/etc/systemd/system/sia-frontend.service`

```ini
[Unit]
Description=Software Issue Assistant - Frontend (static files)
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/sia/src/frontend
ExecStart=/usr/bin/python3 -m http.server 3000 --directory dist
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Or serve via nginx (preferred, see below).

### 5. Nginx Reverse Proxy

**Nginx config** — `/etc/nginx/sites-available/sia`

```nginx
upstream backend {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name sia.example.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name sia.example.com;

    ssl_certificate /etc/letsencrypt/live/sia.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/sia.example.com/privkey.pem;

    # Frontend (static)
    location / {
        root /opt/sia/src/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # API proxy
    location /api/ {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # API docs
    location /docs {
        proxy_pass http://backend;
    }

    location /openapi.json {
        proxy_pass http://backend;
    }
}
```

Enable and test:

```bash
sudo ln -s /etc/nginx/sites-available/sia /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 6. Database (PostgreSQL)

```bash
# Create database and user
sudo -u postgres psql <<EOF
CREATE DATABASE software_issue_assistant;
CREATE USER sia_user WITH PASSWORD 'strong-password-here';
ALTER ROLE sia_user SET client_encoding TO 'utf8';
ALTER ROLE sia_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE sia_user SET default_transaction_deferrable TO on;
ALTER ROLE sia_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE software_issue_assistant TO sia_user;
EOF
```

Update backend `.env`:

```bash
DATABASE_URL=postgresql+asyncpg://sia_user:password@localhost:5432/software_issue_assistant
```

---

## Health Checks & Monitoring

### API Health

```bash
curl https://sia.example.com/api/health
```

Expected result: `{"status": "healthy"}`

### Database Connection

```bash
# SSH into server
ssh user@sia.example.com

# Check backend service
sudo systemctl status sia-backend

# Check logs
sudo journalctl -u sia-backend -n 50
```

### Frontend

Visit https://sia.example.com — should load without errors.

---

## Backup & Recovery

### Database Backup

SQLite (not recommended for production):

```bash
# Backup
cp src/backend/app.db backups/app.db.$(date +%Y%m%d-%H%M%S)
```

PostgreSQL (recommended):

```bash
# Backup
pg_dump -U sia_user software_issue_assistant | gzip > backups/sia-$(date +%Y%m%d-%H%M%S).sql.gz

# Restore
gunzip < backups/sia-YYYYMMDD-HHMMSS.sql.gz | psql -U sia_user software_issue_assistant
```

### Uploaded Documents

```bash
# Backup
tar -czf backups/uploads-$(date +%Y%m%d-%H%M%S).tar.gz src/backend/uploads/

# Restore
tar -xzf backups/uploads-YYYYMMDD-HHMMSS.tar.gz
```

---

## Troubleshooting

| Problem                       | Likely Cause                                | Solution                                              |
| ----------------------------- | ------------------------------------------- | ----------------------------------------------------- |
| `502 Bad Gateway`             | Backend not running or not listening        | `sudo systemctl status sia-backend` and check logs    |
| `CORS error`                  | Frontend and backend on different origins   | Ensure `CORS_ORIGINS` includes frontend URL in `.env` |
| `Database connection refused` | PostgreSQL not running or credentials wrong | Check `DATABASE_URL` and PostgreSQL service status    |
| `Out of disk space`           | Uploads or logs filling disk                | Check `du -sh src/backend/uploads` and `/var/log`     |
| `SSL certificate expired`     | Let's Encrypt cert needs renewal            | `sudo certbot renew` or set up auto-renewal           |

---

## Deployment Checklist

### Pre-Deployment

- [ ] `.env` created with production values (never commit real keys)
- [ ] Database initialized and migrated (`alembic upgrade head`)
- [ ] Frontend built to `dist/` directory
- [ ] HTTPS certificate obtained (via Let's Encrypt or CA)
- [ ] Firewall open for ports 80, 443, and SSH
- [ ] Backup strategy in place for database and uploads

### Post-Deployment

- [ ] API responds to health check (`curl /api/health`)
- [ ] Frontend loads without JavaScript errors
- [ ] Login page accessible and redirects to dashboard after auth
- [ ] File upload works end-to-end
- [ ] Backup job scheduled and tested
- [ ] Logs being collected and monitored
- [ ] HTTPS enforced (redirect HTTP → HTTPS)

---

## Next Steps

1. Learn how to use the deployed system → [User Guide](04-user-guide.md)
