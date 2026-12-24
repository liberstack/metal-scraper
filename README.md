# Metals Market Scraper

Preços de metais preciosos, industriais e siderúrgicos, com site estático no GitHub Pages e atualização a cada 12 horas via GitHub Actions.

## Metais

| Grupo | Metais | Fonte |
|---|---|---|
| Preciosos | Ouro, prata, platina, paládio | Yahoo Finance (diário) |
| Industriais | Cobre, alumínio | Yahoo Finance (diário) |
| Industriais | Níquel, zinco, estanho | FRED/FMI (média mensal) |
| Siderúrgicos | Aço (bobina a quente) | Yahoo Finance (diário) |
| Siderúrgicos | Minério de ferro | FRED/FMI (média mensal) |

## Estrutura

```
.github/workflows/pipeline.yml   automação e deploy
data/                            report.json e report.csv (gerados)
config.json                      lista de metais
main.py                          ponto de entrada
scraper_apis.py                  coleta nas fontes
export.py                        gera os arquivos JSON e CSV
index.html                       interface (CSS e JS inline)
```

## Rodar localmente

```bash
pip install -r requirements.txt
python main.py
python -m http.server
```

Acesse http://localhost:8000.

## Deploy

1. Faça push para a branch `main`.
2. Em **Settings → Pages → Source**, escolha **GitHub Actions**.
3. Na aba **Actions**, rode o workflow `pipeline`.

O workflow roda a cada push, manualmente e às 00:00 e 12:00 UTC (o GitHub pode atrasar o horário agendado).

## Fluxo do Git

O workflow faz commit em `data/`, então atualize antes de enviar mudanças:

```bash
git add .
git commit -m "descrição da mudança"
git pull --rebase origin main
git push
```

Se houver conflito em `data/` durante o rebase, fique com a versão do repositório remoto:

```bash
git checkout --ours data/
git add data/
git rebase --continue
```

## Aviso

O endpoint do Yahoo Finance não é oficial e pode falhar. Os dados são apenas informativos e não são recomendação de investimento.