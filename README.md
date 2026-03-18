# MergerMind — Mock API Server

Mock backend for the VodafoneThree Subscriber Migration Orchestrator (Pega Fest 2026).

## Quick Start (Local)

```bash
pip install -r requirements.txt
python app.py
```

Server runs at `http://localhost:5000`

## Deploy to Render.com (Free Tier)

1. Push this folder to a **GitHub repository**
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Render auto-detects `render.yaml` and configures everything
5. Click **Deploy** — takes ~2 minutes
6. Your URL will be: `https://mergermind-api.onrender.com`

**Important:** Render free tier sleeps after 15 min of inactivity. Hit `/health` to wake it ~30 seconds before your demo.

## Endpoints

### Legacy Billing APIs

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/vodafone/subscriber/{id}` | GET | Vodafone UK subscriber profile |
| `/api/three/subscriber/{id}` | GET | Three UK subscriber profile |

### Network & Plans

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/mocn/coverage/{postcode}` | GET | MOCN coverage status |
| `/api/plans/catalog` | GET | Unified plan catalog |
| `/api/plans/catalog?brand=VOXI` | GET | Filter plans by brand |

### GenAI Services

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/genai/draft-communication` | POST | Draft migration email |
| `/api/genai/generate-offer` | POST | Generate retention offer |

### Migration Execution

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/migration/execute` | POST | Execute billing cutover |

### Utility

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/subscribers/list` | GET | List all available subscriber IDs |
| `/health` | GET | Health check |

## Scenario Switching

Add `?scenario=happy|warning|crisis` to GET endpoints:

```
/api/vodafone/subscriber/VOD-UK-29847561?scenario=happy    → Low risk, clean data
/api/vodafone/subscriber/VOD-UK-55891234?scenario=warning   → Medium risk, some complaints
/api/three/subscriber/THREE-BIZ-00384?scenario=crisis       → High risk, business, no plan match
```

## Demo Subscriber IDs

### Happy Path (Low Risk)
- `VOD-UK-29847561` — Sarah Mitchell, Vodafone Gold, £42.50 ARPU
- `VOD-UK-10234876` — David Chen, Vodafone Silver, £28.00 ARPU
- `THREE-CON-78234` — Priya Sharma, Three Silver, £35.00 ARPU
- `THREE-CON-44001` — Tom Brennan, Three Bronze, £20.00 ARPU

### Warning Path (Medium Risk)
- `VOD-UK-55891234` — Emma Williams, Vodafone Gold, 2 complaints, contract ending soon
- `THREE-CON-62100` — Aisha Khan, Three Gold, 1 complaint, MOCN planned

### Crisis Path (High Risk)
- `THREE-BIZ-00384` — James Thornton, Three Business Platinum, 4 complaints, 5 SIMs, no plan match
- `VOD-UK-99100200` — Robert Pemberton, Vodafone Business Platinum, 3 complaints, MOCN not available
