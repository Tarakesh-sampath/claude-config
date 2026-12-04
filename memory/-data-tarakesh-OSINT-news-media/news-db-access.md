---
name: news-db-access
description: "How to connect to the news-media PostgreSQL DB (credentials in .env, read-only psql wrapper)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 2d79904b-8417-4124-9446-c637fb87f56b
  modified: 2026-10-21T11:26:38.405Z
---

Credentials: `/data/tarakesh/OSINT/news-media/.env` as `NEWS_PG_HOST/PORT/USER/PASSWORD/DBNAME` (PostgreSQL 18 "ShaktiDB").
Read-only wrapper: `/data/tarakesh/.claude_scripts/news-media/pg.sh` (maps to PG* vars, sets `default_transaction_read_only=on`, 60 s statement timeout). Use as `pg.sh -c "<sql>"`.
`raw.gdelt_gkg` is ~140 GB and `raw.scraped_articles` ~49 GB — avoid unindexed scans. `public` schema holds app/user data (alerts, logins, chat), not metric data.
