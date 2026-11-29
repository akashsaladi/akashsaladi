# akashsaladi (GitHub profile README): project guide

For humans and AI agents. Read this first before changing anything in this repo.

## What it is

The special GitHub repo whose `README.md` is shown on **Akash Saladi's** profile page, https://github.com/akashsaladi. Its job is to make a recruiter want to hire him within a few seconds, on desktop and on phones.

## Files

| File | What it is |
|---|---|
| `README.md` | The profile page. Single column, no tables for layout, no emojis, no em dashes. |
| `assets/header.svg` | Animated header: "Akash Saladi" with "EDGE AI · QUANTUM ML · FULL-STACK" below, plus a small ఆ saladi.dev tag. Text is real font outlines (Bricolage Grotesque ExtraBold, Geist Mono), so it renders the same everywhere. |
| `assets/folder.svg` | Small blue folder icon used before each project in the Projects section. |
| `.github/scripts/build-header.py` | Regenerates `assets/header.svg`. Needs `fonttools` and the two font files (see below). |
| `.github/scripts/generate-profile-assets.mjs` | Builds the stats card and the contribution snake. |
| `.github/workflows/snake.yml` | Runs the script above every 12 hours and on push; publishes the images to the `output` branch. |

### Rebuilding the header

```bash
pip install fonttools
# fonts from https://github.com/google/fonts (ofl/bricolagegrotesque, ofl/geistmono)
python .github/scripts/build-header.py <fonts-dir> <path-to-saladi.dev/favicon.svg> assets/header.svg
```

`<fonts-dir>` must contain `bricolage.ttf` and `geistmono.ttf`. The subtitle text is set inside the script.

### The snake

Built by `generate-profile-assets.mjs` from the GitHub contribution calendar. The snake only travels to green (contributed) days: it repeatedly heads for the nearest uneaten green cell, eating any it crosses. Light and dark versions; the README picks one with `<picture>`.

## README sections (top to bottom)

Header SVG · typing line (frontier AI models, LLMs, microcontrollers, quantum ML) · badges (saladi.dev with the ఆ logo, LinkedIn, X, Instagram, Email) · About (Qiskit Fall Fest highlighted in a GitHub "Important" box, NGIS-2026, research intern, EAPCET, open to roles, small code block) · Research · Projects (folder icon, title, Repo and Live links, one-line description) · Tech Stack (skillicons) · GitHub Activity (stats card, snake) · Highlights · Contact.

## Rules

- Commits authored by `akashsaladi` only; never add a Claude co-author line.
- No emojis, no em or en dashes, no "hirishi" (old handle).
- Must work on phones: no side-by-side tables, nothing wider than the screen.
- Links: website https://saladi.dev, email akash@saladi.dev, LinkedIn/GitHub/Instagram `akashsaladi`, X `akash_saladi`.

## History

All dates 2026-11-29 unless noted. Built with Claude Code.

1. Redesigned from a GIF-heavy README into a recruiter-focused one; fixed the snake so it only eats green cells instead of sweeping every cell.
2. Added patent filed, IBM Quantum Qiskit Fall Fest 2026 (Student Executive Lead, Amaravati's first), and later NGIS-2026 (national 5-day workshop, Student Organiser).
3. Moved all links from hirishi to saladi.dev and akashsaladi handles; the 5 hirishi-named repos were made private.
4. Replaced the capsule-render banner with a custom header in the saladi.dev font; badge renamed Website with the ఆ favicon as its logo.
5. Removed all emojis and switched to a single-column, phone-friendly layout; then removed every em and en dash.
6. Projects became compact entries with folder icons and Repo links. `daa_project` was renamed `shortest-path-visualizer`; featured repos got descriptions and topics.
7. Header subtitle set to Edge AI · Quantum ML · Full-Stack; typing line rewritten around frontier AI models.

## Open items (on Akash's side)

- Pin the best repos on the profile, replace the "Believe!!" bio, set the website field to saladi.dev, consider a face photo.
- Unibuddy's Live link (`unibuddy-rouge.vercel.app`) returned 404 when last checked.
