# jamestillotson.me - notes for Claude

James is a sales student and a beginner with code. Explain changes in plain words.

- The site is static: everything lives in `public/`. No build step. `public/index.html` holds all HTML, CSS and JS.
- Deploys: pushing to `main` triggers Cloudflare Workers Builds (`npx wrangler deploy`, Worker `steep-rice-1434`, custom domain jamestillotson.me). From a cloud session, do not run `wrangler deploy` yourself: the session's network proxy replaces Wrangler's asset-upload token and the upload fails with 401. Push to GitHub instead.
- After a deploy, check https://jamestillotson.me/ loads and shows the change.
- Design system (keep it): colors are tokens on `:root` (forest #2F5D50, sage #A8C3A0, gold #E0A43A for numbers only), dark mode via `prefers-color-scheme` plus `[data-theme]`. Fonts: Bricolage Grotesque (headings), Inter (body), IBM Plex Mono (labels), Tinos (resume sheet). Topographic contour lines are drawn by the `TOPO` config in the script.
- Showcase items must keep visible labeled parts (Source, My role, Bottom line, Approach, Outcome, AI used / Takeaway): James's MKTG 1890 grade counts labeled parts.
- The on-page resume must match the PDF word for word: regenerate it from `resume-source/` with `tools/resume_html.py`.
- Never invent facts about James. Only use what he has said or what is in his resume.
