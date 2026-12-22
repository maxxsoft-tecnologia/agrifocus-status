"""Gera o README com a disponibilidade medida por mês e nos últimos 30 dias."""
import csv, glob, datetime as dt

# Horário de Brasília: UTC-3 fixo (sem horário de verão desde 2019); evita depender da base tzdata.
BRT = dt.timezone(dt.timedelta(hours=-3), "BRT")

def brt(iso):
    """Converte "AAAA-MM-DDTHH:MM:SSZ" (UTC) para dd/mm/aaaa HH:MM no horário de Brasília."""
    d = dt.datetime.strptime(iso, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
    return f"{d.astimezone(BRT):%d/%m/%Y %H:%M}"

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
       "Dados brutos em `dados/AAAA-MM.csv` (horário UTC). Medição iniciada em 21/12/2026.", "",
       "**Página de status:** https://maxxsoft-tecnologia.github.io/agrifocus-status/", "",
       f"Atualizado em {agora.astimezone(BRT):%d/%m/%Y %H:%M} (horário de Brasília).", "",
       "| Período | Checagens | Disponibilidade |", "|---|---|---|",
       f"| Últimos 30 dias | {len(ult30)} | {pct(ult30):.2f}% |"]
for m in sorted(meses, reverse=True):
    out.append(f"| {m} | {len(meses[m])} | {pct(meses[m]):.2f}% |")
falhas = [r for r in linhas if r["no_ar"] == "0"][-10:]
if falhas:
    out += ["", "## Últimas falhas", "", "| Data (horário de Brasília) | Página inicial | Versão |", "|---|---|---|"]
    out += [f"| {brt(r['data_utc'])} | {r['home_status']} | {r['versao_status']} |" for r in reversed(falhas)]
open("README.md", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
