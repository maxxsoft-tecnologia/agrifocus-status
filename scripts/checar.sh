#!/usr/bin/env bash
# Mede a disponibilidade da agrifocus.app de fora (GitHub Actions) e grava uma linha por checagem.
# Considera "no ar" quando a página inicial e o arquivo de versão respondem 200 em até 15 s.
set -u
MES=$(date -u +%Y-%m)
ARQ="dados/$MES.csv"
mkdir -p dados
[ -f "$ARQ" ] || echo "data_utc,home_status,home_ms,versao_status,versao_ms,no_ar" > "$ARQ"
medir() { curl -s -o /dev/null -m 15 -w "%{http_code},%{time_total}" "$1" | awk -F, '{printf "%s,%d", $1, $2*1000}'; }
H=$(medir "https://agrifocus.app/")
V=$(medir "https://agrifocus.app/assets/versao.json")
OK=0; [ "${H%%,*}" = "200" ] && [ "${V%%,*}" = "200" ] && OK=1
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ),$H,$V,$OK" >> "$ARQ"
python3 scripts/resumo.py
