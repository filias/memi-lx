# memi lisboa

A Lisbon memory card game built on [memi-engine](https://github.com/filias/memi-engine).

Live at [lx.memi.click](https://lx.memi.click). Pushes to `main` auto-deploy via GitHub webhook.

## Categories

- **Cultura: Metro** — stations of the Lisbon Metro
- **Cultura: Monumentos** — Lisbon monuments, landmarks and squares
- **Cultura: Museus** — Lisbon museums, from their buildings
- **Geografia: Bairros** — neighbourhoods: Alfama, Mouraria, Bairro Alto…
- **Geografia: Miradouros** — viewpoints: Santa Luzia, Graça, Santa Catarina…
- **Geografia: Freguesias** — the 24 civil parishes of Lisbon

Atrações was split into Bairros, Museus and Monumentos in December 2026;
`/atracoes` (and its shared cards) redirect to `/bairros`.

Bairros, Miradouros, Museus and a few Monumentos use a Commons photo picked
by hand (`FILES` / `COMMONS_FILES` in `memi_lx/categories/`), not the
Wikipedia article's lead picture, which is often a logo, a map or shows the
answer written on the building.

## In English

The game is also playable in English at [/en/](https://lx.memi.games/en/),
with a `pt | en` switch in the header (memi-engine 0.11.0's `languages`). The
English interface and about page are in `languages` in `memi_lx/app.py`;
answers and tags come from the `EN` dicts in `memi_lx/categories/`. Proper
names English keeps in Portuguese (Alfama, Praça do Comércio, the bairros,
the metro stations and parishes) have no entry and show as they are.

## Setup

```bash
uv sync
uv run python -m memi_lx.app
```
