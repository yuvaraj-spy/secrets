# Vault + PostgreSQL Setup Documentation

## 1. Objective
Setup HashiCorp Vault with PostgreSQL backend in Docker for managing secrets.

---

## 2. Prerequisites
- **OS**: Windows/Linux VM (Oracle VirtualBox)
- **Docker & Docker Compose** installed
- **PostgreSQL image**: `postgres:14`
- **Vault image**: `vault:1.15.0`
- **VS Code / Terminal** access

Ensure the following files are present in the project folder:
- `docker-compose.yml`
- `db-init/init.sql`
- `vault-config/vault.hcl`

---

## 3. Directory Structure
```
vault-demo/
│
├── docker-compose.yml
├── db-init/
│   └── init.sql
├── vault-config/
│   └── vault.hcl
├── screenshots/
└── DOCUMENTATION.md
```

> Create a `screenshots/` folder inside the main project (`vault-demo/`) to store all screenshots.

---

## 4. Environment Variables / Configurations
**Postgres**
```
POSTGRES_USER=vaultuser
POSTGRES_PASSWORD=<your_password>
POSTGRES_DB=vaultdb
```

**Vault**
```
VAULT_DEV_ROOT_TOKEN_ID=<your_root_token>
VAULT_ADDR=http://127.0.0.1:8200
```

---

## 5. Pre-Task Checklist
Before starting, verify:

1. Docker is running:  
   ```bash
   docker --version
   docker-compose --version
   ```

2. Required images are pulled:  
   ```bash
   docker pull postgres:14
   docker pull vault:1.15.0
   ```

3. Directories and files exist:  
   - `docker-compose.yml`
   - `db-init/init.sql`
   - `vault-config/vault.hcl`

4. Ports are free (usually 5432 for Postgres, 8200 for Vault)

---

## 6. Screenshot Instructions

Take screenshots at these points and save them in `screenshots/`:

| Step | What to Capture | Filename Suggestion |
|------|----------------|------------------|
| 1 | Directory structure and files | `01_directory_structure.png` |
| 2 | Docker images pulled successfully | `02_images_pulled.png` |
| 3 | Running `docker-compose up -d` | `03_docker_compose_up.png` |
| 4 | Container running (`docker ps`) | `04_containers_running.png` |
| 5 | Logs verification (`docker logs <container>`) | `05_container_logs.png` |
| 6 | Any error messages (if occurs) | `06_error.png` |

---

## 7. Notes
- Always start with a fresh terminal session.
- Keep a backup of your `.env` or config files.
- Ensure passwords/tokens are not shared publicly.

---
