# JuiceLab Backend — Partie 1

Base du backend FastAPI : configuration, connexion PostgreSQL, CORS et endpoint de vérification.

## 1. Prérequis
- Python 3.11 ou plus récent
- Docker Desktop (recommandé pour PostgreSQL)

## 2. Installation sous Windows (PowerShell)

```powershell
cd juicelab_backend_partie1
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Démarrer PostgreSQL :

```powershell
docker compose up -d
```

Démarrer l'API :

```powershell
uvicorn app.main:app --reload
```

## 3. Vérification
- API : http://127.0.0.1:8000
- Swagger : http://127.0.0.1:8000/docs
- Santé : http://127.0.0.1:8000/api/v1/health

Le endpoint `health` vérifie aussi que PostgreSQL répond.

## 4. Structure

```text
app/
  api/
    routes/
      health.py
    router.py
  core/
    config.py
  db/
    base.py
    session.py
  models/
    __init__.py
    user.py
  main.py
```

## 5. Étape suivante
La partie 2 ajoutera l'authentification : modèle utilisateur complet, inscription, connexion, hachage sécurisé des mots de passe, JWT, endpoint `/me` et protection des routes.
# jusAppBackend
