# 🏗️ Simple 3-Tier Web App on AWS

### Architecture
- **Frontend (Tier 1):** NGINX (port 80)
- **Backend (Tier 2):** Flask + Gunicorn (port 5000)
- **Database (Tier 3):** PostgreSQL (RDS)

### Flow
User → NGINX → Flask → PostgreSQL

### Folders
- `frontend/` → index.html, nginx config  
- `backend/` → Flask app, requirements, systemd file  

### How to Run
1. Launch EC2s for frontend & backend.
2. Configure RDS PostgreSQL DB.
3. Update NGINX backend IP.
4. Start gunicorn & nginx services.
5. Access via public IP.

