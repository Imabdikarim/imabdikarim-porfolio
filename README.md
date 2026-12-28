# Abdikarim — Portfolio V3

A three-page Vue 3 + Tailwind CSS portfolio, updated from the supplied project. Includes your existing portrait, project illustrations, public project API, fallback projects, exact contact address, and GitHub link.

## Run locally

Requirements: Node 20.19+ or Node 22.12+ (Node 24 recommended), npm.

```bash
npm ci
npm run dev
```

Open the local URL printed by Vite. For a production build:

```bash
npm run build
npm run preview
```

The lockfile includes all required dependencies, so there is no need to install packages individually. New libraries: GSAP and ScrollTrigger (homepage motion), Three.js (3D laboratory), CodeMirror 6 and its HTML/CSS/JavaScript language packages (editor). Existing Vue, Vue Router, Tailwind, Vite and Lucide remain.

## Pages

- `/`: long home, selected work, about, work status, services, process, toolkit, interactive UI demos, principles, lab and contact links.
- `/lab`: 25 working experiments, category/search filters, shareable experiment hashes, and eight searchable copyable reference snippets. The code playground includes four templates, sandboxed execution, console, responsive preview, local save, copy and export.
- `/contact`: two-step inquiry with validation, review and copy; opens the user's email application without sending automatically. Preserves current employment and not-looking-for-work wording.

Legacy `/about` and `/work` redirect to their homepage sections. Vercel history-mode rewrites cover all three pages and legacy routes.

## Customize

- `src/data/profile.js`: contact address, GitHub and skills.
- `src/data/projects.js`: local fallback projects and existing Laravel API integration. Set `VITE_PROJECTS_API_URL` in `.env.local` to override the endpoint. The app shows fallback projects if the API is unreachable.
- `src/assets/me.jpg`: original portrait. Note that the existing image itself contains a circular backdrop; the page uses a simple rectangular image frame.
- `src/pages/HomePage.vue`: homepage copy and services.
- `src/pages/LabPage.vue` and `src/components/lab/`: experiments and reference library.
- `src/styles/main.css`: theme tokens, layouts and animation styling.

## Validation

`npm run build` produces the deployable `dist/` directory. The optional browser smoke test uses Python + Playwright and Chromium. Install `pip install playwright` and `playwright install chromium`, then start Vite:

```bash
npm run preview -- --host 127.0.0.1 --port 4173
# in another terminal:
python tests/smoke.py
python tests/motion.py
```

Set `CHROMIUM_PATH` if using a system Chromium binary. The smoke test intentionally intercepts the project API to ensure the fallback works. It does not submit emails or modify the backend. 3D requires a browser with WebGL; the app displays an explanatory fallback where unavailable. CodeMirror and Three.js are loaded only when their experiments are opened; bundlers may warn that their independent chunks exceed 500 kB.

No server-side contact submission, authentication or deployment changes were made. The browser playground is for trusted local experimentation, not a hardened untrusted-code hosting service; its sandbox and resource restrictions should not be treated as a complete security guarantee.
# imabdikarim-porfolio
