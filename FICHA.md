# Ficha — CSalcedoDataBI

> Card of this repo. Its reviewer (`.claude/agents/experto.md`) reads it on every PR.
> Maintained with the maintainer's internal rules.
> Changing this card requires a new approval.

## Qué es

- **What it builds and for whom:** the GitHub profile page of Cristóbal Salcedo: a README with a
  banner, a showcase of visuals and activity blocks (articles, templates, repos, releases) that a
  weekly workflow regenerates from the site RSS and the GitHub API.
- **Role:** output-public (portfolio).
- **Public/private twin:** none.

## Norte

- **Current plan:** [#33](https://github.com/CSalcedoDataBI/CSalcedoDataBI/issues/33) and
  [#34](https://github.com/CSalcedoDataBI/CSalcedoDataBI/issues/34).
- **What this repo is NOT:** a store of owner-only data (repo traffic, clones, views); a website (the
  site lives elsewhere); a place for tools that other repos install.

## Zonas protegidas

What is not touched without a plan step that names it:

- The generated README blocks between `<!-- actividad:start -->`/`end`, `repos`, `blog`, `plantillas`
  and `releases` markers — `profile/scripts/update_profile.py` rewrites them; hand edits are lost and
  a broken marker breaks the weekly update.
- `.github/workflows/profile-update.yml` — the weekly job that commits the README.
- `profile/banner-dark.svg`, `profile/banner-light.svg` and `profile/showcase/` — linked from the README.
- No repo traffic data is stored or published here again.

## Capa y feedback

- **Node layer:** none.
- **Feedback skill:** none. Issues on this repo.

## Check y experto

- **Required CI check:** `lint-and-test` in the ruleset of `main`
- **Test suite:** `python -m pytest profile/scripts/test_update_profile.py`
- **Runner:** GitHub (public repo)
- **Formato de tag:** none (the profile is not versioned)
- **Experto:** `.claude/agents/experto.md`
- **Directory plugin?:** no
- **Visible parts Cristóbal approves:** the rendered profile README (github.com/CSalcedoDataBI).

## Aprobación

Aprobada: 2026-12-21 (parent, by delegation)
