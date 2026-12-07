# QueryShield

Linguagem natural para SQL com validação por AST (SQLGlot) e protecções impostas pelo Postgres (role read-only, RLS por vendedor, timeouts/limites).

## Stack
Python >=3.12 · Postgres · Frontend Vite + React 19 + CodeMirror SQL.

## Directórios
`backend/` · `db/` · `eval/` · `semantic/` · `scripts/` · `tests/` · `frontend/` · `openspec/{changes,specs,config.yaml}`

## Comandos
- Testes: `pytest`
- Lint: `ruff check .` (line-length 100)
- Stack: `docker compose up` (db, migrate, api, web); Dockerfile.backend / Dockerfile.frontend
- Frontend (em `frontend/`): `npm run dev` e `npm run build`.

## Regras
- Defesa em profundidade: a validação AST nunca substitui as garantias do Postgres (RLS, role read-only).
- Nunca executar SQL gerado com role com escrita.
- Specs em `openspec/`; sem segredos no repo.
- Trabalhar neste repositório. Consultar apenas a spec relevante em `openspec/specs/` ou na mudança activa em `openspec/changes/`. Abrir `docs/briefing.md` quando for necessário recuperar os objectivos originais.
