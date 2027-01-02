# Disponibilidade da agrifocus.app — monitor externo

Medição independente do servidor: a cada 5 minutos (uma execução longa do GitHub Actions
mede em laço e encadeia a próxima; a agenda de hora em hora só religa a cadeia),
a página inicial e `assets/versao.json` precisam responder HTTP 200 em até 15 s.
Dados brutos em `dados/AAAA-MM.csv` (horário UTC). Medição iniciada em 21/12/2026.

**Página de status:** https://maxxsoft-tecnologia.github.io/agrifocus-status/

Atualizado em 01/01/2027 23:01 (horário de Brasília).

| Período | Checagens | Disponibilidade |
|---|---|---|
| Últimos 30 dias | 3002 | 99.93% |
| 2027-01 | 311 | 100.00% |
| 2026-12 | 2691 | 99.93% |

## Últimas falhas

| Data (horário de Brasília) | Página inicial | Versão |
|---|---|---|
| 31/12/2026 08:44 | 000 | 200 |
| 28/12/2026 12:41 | 200 | 000 |
