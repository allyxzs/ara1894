<p align="center"><img src="assets/demo.gif" alt="ARA 1894 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1894 logo" width="120"></p>

# ARA 1894 — Planejador de Região Vinícola

**Fileiras de vinhedo, paradas de degustação e rodízio justo de motorista da vez — local e responsável.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1894/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1894 monta uma rota por região vinícola com linha do tempo de estradas e degustações, reveza o motorista da vez trecho a trecho para ele nunca degustar na parada para a qual dirigiu, soma o custo de degustação só de quem degusta e alerta sobre motorista único, estrada longa ou término tarde.

- Dashboard escuro premium com metáfora, paleta e interação próprias
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística
- Gráfico SVG gerado pelo próprio código, reproduzível byte a byte

## Interface

![ARA 1894](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, só biblioteca padrão)

```bash
./bin/ara1894 demo
./bin/ara1894 route exemplo/wineries.json
./bin/ara1894 grafico assets/grafico.svg
./bin/ara1894 serve   # http://127.0.0.1:18940
make check
```

## Demo determinística

```text
ARA 1894 — Wine Region Trip Planner (demo, 2026-12-18)
- 10:35 Casa Aurora Vineyards    driver Ana    tasters Bruno, Carla · stop cost 90.00 · depart 11:35
- 12:00 Quinta do Vale           driver Bruno  tasters Ana, Carla · stop cost 76.00 · depart 12:50
- 13:30 Adega Serra Roxa         driver Carla  tasters Ana, Bruno · stop cost 104.00 · depart 14:40
- 15:00 Vinhedo Lago Azul        driver Ana    tasters Bruno, Carla · stop cost 60.00 · depart 15:45
4 stops · drive 120 min · tasting total 330.00 · finish 15:45 · driver never tastes
```

## Entrada de exemplo

Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline — veja [`exemplo/`](exemplo/).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1894","porta":18940}` |
| GET | `/api/demo` | plano da demo determinística em JSON |
| POST | `/api/route` | sua entrada JSON, no mesmo formato do exemplo |

## Testes

`make check` — testes unitários/de integração (incluindo paridade dos dicionários EN/PT/ES e os três READMEs), demo, comando no exemplo e diff byte a byte do gráfico.

## Privacidade

Local-first: o servidor escuta só em 127.0.0.1, sem conta, sem telemetria, sem CDN e sem chamada de rede externa. Sua entrada nunca sai da sua máquina.

## Limites honestos

Nunca beba e dirija: o motorista da vez não deve degustar nada, e a lei local sobre álcool sempre vence este planejador. As vinícolas da demo são fictícias; reserve as degustações antes.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
