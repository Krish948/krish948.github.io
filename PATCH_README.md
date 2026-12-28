# Recruiter overview update

Target: https://krish948.github.io/recruiter.html

## Deploy (only two public website files need changing)
1. Extract this archive.
2. In the existing GitHub Pages repository root, replace **recruiter.html** and **style.css** together in one commit.
3. Retain all other portfolio files, folders, and the existing resume.pdf.
4. Optionally update maintenance/build.py and maintenance/projects.json (these are the static generator and its existing data; not needed at runtime). Doing so retains the recruiter changes when the site is regenerated later.
5. When GitHub Pages deployment completes, open https://krish948.github.io/recruiter.html and hard-refresh. Select Print overview, choose A4 or Letter, and disable browser headers and footers for a clean printable PDF.

## Fill the edit slots
- The awards year/organizer/team count are intentionally marked when not confirmed. The 24-hour Design Hackathon year is 2026 based on the earlier portfolio information.
- Replace [metric] in the leadership impacts and experience outcome statements with verified numbers.
- Replace the three disabled Live demo # links with the actual public URLs when available; remove aria-disabled, tabindex, title, and the URL pending screen-reader span for the new working links. You can also set demo_url in maintenance/projects.json and rerun the builder.
- No missing award detail, team count, individual metrics or demo URL has been invented.

## Scope and validation
Only recruiter.html and the appended recruiter-scoped CSS rules affect the public UI. No other HTML page, script, project assets, or résumé content was changed.
All 16 HTML pages and 373 internal links/assets passed the static checks; all 12 existing logic tests passed; a recruiter-specific source validation covered all five requested groups of changes.
The print stylesheet is designed for a compact A4/Letter overview (1 page target; up to 2 pages with filled slots), but the actual browser print page count could not be verified in this environment because a Chromium executable is missing. Preview the printer layout before distributing the PDF.
The updated page was not committed remotely because GitHub write access is denied.
