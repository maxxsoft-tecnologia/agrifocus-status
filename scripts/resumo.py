"""Gera o README com a disponibilidade medida por mês e nos últimos 30 dias."""
import csv, glob, datetime as dt

linhas = []
for arq in sorted(glob.glob("dados/*.csv")):
    with open(arq, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            linhas.append(r)

def pct(rs):
    return 100.0 * sum(int(r["no_ar"]) for r in rs) / len(rs) if rs else 0.0

agora = dt.datetime.now(dt.timezone.utc)
limite = (agora - dt.timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ")
ult30 = [r for r in linhas if r["data_utc"] >= limite]
meses = {}
for r in linhas:
    meses.setdefault(r["data_utc"][:7], []).append(r)

out = ["# Disponibilidade da agrifocus.app — monitor externo", "",
       "Medição independente do servidor: a cada 5 minutos (uma execução longa do GitHub Actions",
       "mede em laço e encadeia a próxima; a agenda de hora em hora só religa a cadeia),",
       "a página inicial e `assets/versao.json` precisam responder HTTP 200 em até 15 s.",
       "Dados brutos em `dados/AAAA-MM.csv`. Medição iniciada em 21/12/2026.", "",
       f"Atualizado em {agora:%d/%m/%Y %H:%M} UTC.", "",
       "| Período | Checagens | Disponibilidade |", "|---|---|---|",
       f"| Últimos 30 dias | {len(ult30)} | {pct(ult30):.2f}% |"]
for m in sorted(meses, reverse=True):
    out.append(f"| {m} | {len(meses[m])} | {pct(meses[m]):.2f}% |")
falhas = [r for r in linhas if r["no_ar"] == "0"][-10:]
if falhas:
    out += ["", "## Últimas falhas", "", "| Data (UTC) | Página inicial | Versão |", "|---|---|---|"]
    out += [f"| {r['data_utc']} | {r['home_status']} | {r['versao_status']} |" for r in reversed(falhas)]
open("README.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
