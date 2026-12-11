# Scape

Scape is a job-search prototype designed to make finding relevant openings calmer and less repetitive. Its interface brings sample job listings, search, and profile previews together in one place.

## Current features

- Search sample job openings by title or company and filter by location or category.
- Save openings for the current page session.
- Switch between light, dark, and system themes. The selected theme is stored in the browser.
- Preview job-seeker and employer profiles, including profile visibility settings.
- Browse informational, stories, contact, and account-preview pages.
- Use a responsive layout with keyboard and reduced-motion support.

## Run locally

No build step or package installation is required. Open this file in a modern browser:

`S@cape~Front-end/Scape – Escape the endless job board scroll.html`

Alternatively, start a local static server from the project root:

```powershell
python -m http.server 8000
```

Then open `http://localhost:8000/S@cape~Front-end/Scape%20%E2%80%93%20Escape%20the%20endless%20job%20board%20scroll.html`.

## Project status

This is a front-end preview. Job listings and stories are sample content; login, signup, alerts, and account features are not connected to a backend. The contact form opens the user's email application rather than sending data to a service.

## Project files

- `S@cape~Front-end/` — standalone HTML prototype and logo asset.

No backend implementation is included yet.
