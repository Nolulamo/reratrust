# RERA Trust website

A one-page website for RERA Trust in Zimbabwe.

## Editing and building

Edit `index.src.html`, then build with Python 3 (no dependencies needed):

```sh
python build.py
```

`index.html` is generated. Logos are embedded in it, but photos load from
`images/`, so always deploy the generated page together with that folder.
See `AGENTS.md` for content, design, and accessibility requirements.

## Deploying to GitHub Pages

1. Push this project to the `main` branch of your GitHub repository.
2. Open the repository's **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. Open **Actions → Deploy to GitHub Pages → Run workflow** and run it on `main`.

The workflow builds the page with `build.py` and publishes only `index.html`
and `images/`. Future pushes to `main` rebuild and deploy automatically.
The deployment's website link appears in the workflow run and in **Settings → Pages**.

For free GitHub accounts, use a public repository. GitHub Pages also supports
private repositories on eligible paid plans.
