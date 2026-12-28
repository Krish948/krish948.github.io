# Krish Gupta — Portfolio 2.0

Static, responsive personal portfolio for **https://krish948.github.io/**. No runtime dependencies, paid hosting, database, third-party AI API, tracking pixel, or build service is required.

## Publish / update the existing GitHub Pages site

1. Download and extract the ZIP. Open the extracted folder (the one containing `index.html`).
2. Open https://github.com/Krish948/krish948.github.io and select the `main` branch.
3. Use **Add file → Upload files**. Drag the contents of the extracted folder, including the `assets`, `projects`, `notes`, `maintenance`, `tests` folders and the root files. Do not upload the ZIP itself or nest everything inside a new parent directory. Keep the existing `.nojekyll` file; it is also included.
4. Commit the changes together. The optional `.github/workflows/portfolio-check.yml` file enables source checks on future pushes; if the browser hides dot-folders you can add it separately or omit it. No need to delete old files first.
5. Confirm **Settings → Pages → Deploy from a branch → main → / (root)**. Wait for the Pages workflow to finish, then visit https://krish948.github.io/ . Hard refresh if necessary.
6. Check desktop and mobile navigation, the project filters, one case study, Recruiter View, PDF download, theme, assistant, and terminal.

## Preview locally

Double-click `index.html` for a basic preview, or run a local HTTP server (recommended for clipboard and link testing):

```bash
python -m http.server 8765
```

Open http://localhost:8765/ .

## What is included

- Original dark-green identity with a CSS 3D orbital hero, pointer tilt, scroll reveals, active navigation, lightweight animations and reduced-motion styles.
- Persisted dark/light appearance, mobile navigation and command palette (Ctrl/Cmd + K).
- Ten project cards, category and text filtering, ten deep-linkable project case studies, correct public repository links, original CampusFix screenshot and DP Mango Mart project imagery. Other graphics are explicitly identified as workflow illustrations.
- Résumé-backed experience, education, leadership, awards and certifications; two technical notes based on documented projects.
- A recruiter-friendly print layout, PDF view and exact PDF download.
- Local knowledge assistant and scripted developer terminal. The assistant uses factual matching, not an external generative model. The terminal does not execute operating-system commands.
- Contact email, copy and share interactions, and a real portfolio QR code.
- SEO description, canonical links, Open Graph and Twitter metadata, social sharing image, schema.org metadata, sitemap, robots.txt, 404 page and a privacy note.
- Source-level validation and optional GitHub Actions checks. No global visitor analytics are installed.

## Update your content

All public pages are plain HTML and can be edited without a framework. For consistent changes, edit `maintenance/projects.json` for projects, or the profile arrays in `maintenance/build.py` for timeline, certifications, skills and notes, then run:

```bash
python maintenance/build.py
python tests/verify.py
node --test tests/logic.test.cjs
```

The builder regenerates HTML, data.js, sitemap and theme metadata; it preserves style.css, app.js, logic.js, images and the PDF. To replace your résumé, overwrite root `resume.pdf` with a new PDF and run the builder so its cache-busting query version is updated automatically. For this release, the exact PDF SHA-256 is:

`5b3a2cc28d902764b8f3192aef4fde1e9670602903dba925526cc36aba57b8f4`

Keep the QR code pointing to your public GitHub Pages URL. For changes to your URL or social card, replace the corresponding image assets.

## Verification

Run from the extracted website root:

```bash
python tests/verify.py
node --check app.js
node --check logic.js
node --check data.js
node --test tests/logic.test.cjs
```

For real browser smoke tests, install Playwright in a separate local development folder or in a temporary checkout (don't upload node_modules). Run `npm install --no-save playwright` and `npx playwright install chromium`, start the local HTTP server, then execute `node tests/browser-smoke.cjs`. Set PORTFOLIO_TEST_URL to a different test root (must end in a slash). Optionally set CHROMIUM_PATH if using an installed Chromium executable. Test files are designed for the current release and may need updates after content changes.

## Evidence and limitations

The case studies use the previously provided résumé and project descriptions; publicly visible GitHub documentation from FreelanceFlow, CampusFIx, SkillWorth, IntelMesh, Satark, VEER and IronWall; project context for TrapNet and BankBridge AI; and an existing DP Mango Mart deployment package limited to its feature descriptions and public-design imagery. No internal source configuration, database or credentials from those projects are included.

CampusFix is described as a pilot candidate, TrapNet as a private pilot and DP Mango Mart as a deployment package. No invented usage numbers, production readiness, security certification or unverified demo URLs are claimed. A personal photograph, certificate scans, verified demo URLs and individual contribution details can be added when provided. README evidence links are not certification links.

The exact latest PDF has three pages and is unchanged. It contains the previously shared contact information. If desired, remove any personal information from a separate revised PDF before publishing a future version.

The full browser smoke test could not run in the build environment because its Chromium executable was unavailable. Local source-level tests and validation passed; confirm live mobile rendering, keyboard navigation, clipboard support and Lighthouse metrics after deployment. No live publication was made by the builder because GitHub integration write access returned HTTP 403.
