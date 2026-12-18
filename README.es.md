<p align="center"><img src="assets/demo.gif" alt="ARA 1894 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1894 logo" width="120"></p>

# ARA 1894 — Planificador de Región Vinícola

**Hileras de viñedo, paradas de cata y rotación justa de conductor designado — local y responsable.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1894/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1894 arma una ruta por región vinícola con línea de tiempo de carreteras y catas, rota el conductor designado tramo a tramo para que nunca cate en la parada a la que condujo, suma el coste de cata solo de quienes catan y avisa sobre conductor único, carretera larga o final tardío.

- Panel oscuro premium con metáfora, paleta e interacción propias
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo offline determinista
- Gráfico SVG generado por el propio código, reproducible byte a byte

## Interfaz

![ARA 1894](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, solo biblioteca estándar)

```bash
./bin/ara1894 demo
./bin/ara1894 route exemplo/wineries.json
./bin/ara1894 grafico assets/grafico.svg
./bin/ara1894 serve   # http://127.0.0.1:18940
make check
```

## Demo determinista

```text
ARA 1894 — Wine Region Trip Planner (demo, 2026-12-18)
- 10:35 Casa Aurora Vineyards    driver Ana    tasters Bruno, Carla · stop cost 90.00 · depart 11:35
- 12:00 Quinta do Vale           driver Bruno  tasters Ana, Carla · stop cost 76.00 · depart 12:50
- 13:30 Adega Serra Roxa         driver Carla  tasters Ana, Bruno · stop cost 104.00 · depart 14:40
- 15:00 Vinhedo Lago Azul        driver Ana    tasters Bruno, Carla · stop cost 60.00 · depart 15:45
4 stops · drive 120 min · tasting total 330.00 · finish 15:45 · driver never tastes
```

## Entrada de ejemplo

Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente offline — mira [`exemplo/`](exemplo/).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1894","porta":18940}` |
| GET | `/api/demo` | plan de la demo determinista en JSON |
| POST | `/api/route` | tu entrada JSON, con la misma forma que el ejemplo |

## Pruebas

`make check` — pruebas unitarias/de integración (incluyendo paridad de diccionarios EN/PT/ES y los tres README), demo, comando en el ejemplo y diff byte a byte del gráfico.

## Privacidad

Local-first: el servidor escucha solo en 127.0.0.1, sin cuenta, sin telemetría, sin CDN y sin llamadas de red externas. Tu entrada nunca sale de tu máquina.

## Límites honestos

Nunca bebas y conduzcas: el conductor designado no debe catar nada, y la ley local sobre alcohol siempre gana a este planificador. Las bodegas de la demo son ficticias; reserva las catas antes.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
