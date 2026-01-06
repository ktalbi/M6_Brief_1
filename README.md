# M6_Brief_1 : Prefect – Periodic Random Check (Docker Compose)

Ce projet met en place un **Prefect Server** et un **flow Prefect** exécuté périodiquement, le tout orchestré avec **Docker Compose**.

Le flow génère une valeur aléatoire entre `0` et `0.9` toutes les 30 secondes et journalise un message en fonction du résultat.

---

## Arborescence du projet

```
.
├── docker-compose.yml
├── Dockerfile
├── flow.py
└── README.md
```

---

## Description des services

### 1 `prefect-server`
- Fournit :
  - l’API Prefect
  - l’interface Web (UI)
  - l’orchestration des flows
- Accessible sur :  
   http://localhost:4200

### 2️ `flow`
- Conteneur qui :
  - contient le code du flow (`flow.py`)
  - enregistre et exécute le flow via `.serve()`
- Communique avec le serveur Prefect via :
  ```
  http://prefect-server:4200/api
  ```

---

## Fonctionnement du flow

- Nom du flow : **`periodic-model-check-flow`**
- Fréquence : **toutes les 30 secondes**
- Logique :
  1. Génère une valeur aléatoire ∈ [0, 0.9]
  2. Si la valeur ≥ 0.5 → log `INFO`
  3. Sinon → log `CRITICAL`

---

## Prérequis

- Docker ≥ 20.x
- Docker Compose v2 (`docker compose`)

---

## Lancer le projet

```bash
docker compose up --build
```

---

## Arrêter le projet

```bash
docker compose down
```

Pour supprimer aussi les données persistées :
```bash
docker compose down -v
```

---

## Débogage

```bash
docker compose logs -f prefect-server
docker compose logs -f flow
```

---


