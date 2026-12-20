# ChangeLens legal website

A static Vercel website with editable Markdown policies and pre-rendered HTML.

## Before publishing

These documents are project-specific drafts, not legal advice, and have not been approved by a lawyer. Review actual deployed functionality and data practices against the text. Confirm the identity and contact email of the legal operator, retention schedules for every record class, provider configuration, and applicable jurisdiction/privacy obligations. Identify a grievance contact as required by applicable law.

Replace these placeholders in **both** Markdown files:

- `[POWERPUFF BOYS]` — the legal individual or organization responsible for ChangeLens.
- `[divyamgupta812@gmail.com]` — an actively monitored public contact address.
- `[20 December,2026]` — the date the final documents take effect.

Then run `python render.py` (or `py render.py` on Windows). No Python packages are required. Verify that the HTML in public/ contains no unresolved placeholders.

## Deploy on Vercel

1. Extract the ZIP to a new folder.
2. Complete the review and replacements above and regenerate the HTML.
3. Push the extracted folder to a dedicated GitHub repository.
4. Import that repository into Vercel as a new project. Use the Other framework preset, leave the build command empty, and set Output Directory to `public` if prompted.
5. Deploy. Only the contents of public/ are intended to be served.
6. Open both policy URLs and confirm they load correctly.

Alternatively run `npx vercel --prod` from the extracted project directory and follow the setup prompts.

## URLs

If the Vercel project URL is https://your-project.vercel.app:

- Legal home: https://your-project.vercel.app/
- Privacy policy: https://your-project.vercel.app/privacy
- Terms of service: https://your-project.vercel.app/terms

Use your actual deployed URL in the Bitbucket OAuth client's Privacy Policy URL and End User License Agreement URL fields, and anywhere else the application requires legal links.

## Editing

Edit PRIVACY_POLICY.md and TERMS_OF_SERVICE.md, run the renderer, then redeploy. The generated HTML is committed as a static output so the deployment requires no Markdown parser, Python runtime, client-side JavaScript, dependency installation or external font service.
