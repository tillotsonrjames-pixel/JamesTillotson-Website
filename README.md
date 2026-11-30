# jamestillotson.me

James Tillotson's career portfolio: sales results, projects (War Table, /blueprint, the AI career context file, handmade guitars), resume, involvement and contact.

## How it works
- `public/` is the whole website: `index.html`, photos in `public/img/`, the War Table clip, and the resume PDF in `public/resume/`.
- Cloudflare hosts it. The Worker `steep-rice-1434` serves `public/` at **jamestillotson.me** (settings in `wrangler.jsonc`).
- Pushing to `main` deploys automatically through Cloudflare Workers Builds.

## Updating the resume
1. Edit `resume-source/James_Tillotson_resume.docx` and export it as `public/resume/James_Tillotson_resume.pdf`.
2. The resume shown on the page is generated from the Word file so the two never drift apart:
   `python3 tools/resume_html.py resume-source/James_Tillotson_resume.docx` prints the HTML that goes inside `<article class="paper">` in `public/index.html`.
