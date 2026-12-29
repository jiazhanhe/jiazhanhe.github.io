# Zhanhe Jia · Research and writing

Source for **https://jiazhanhe.github.io/**, a static Hugo site. The matching GitHub organization and repository must be `jiazhanhe/jiazhanhe.github.io`. No database or external font service is required.

## Editing

- `content/_index.md`: public links and a short homepage introduction below the second `---`. Leave unneeded links blank. The site name comes from `hugo.toml`.
- `content/about/_index.md`: the longer biography and the `experience`, `awards`, `service` lists. Each list item takes `when`, `title` and optional `detail` and `url`. The About link appears once there is a biography, a list item or a CV. For a local CV, put the file in `static/cv.pdf` and set `cv: /cv.pdf` on the homepage.
- `content/research/<slug>/index.md`: use `category: publications`, `funding`, `patents`, `projects` or `open-source`. Only the latest three publications marked `featured: true` appear on the homepage. Set `summary` for the one-line description. `authors` is an ordered list of names; `my_name` can override name matching. Use `author_note` to describe contributions, `journal` for italicized journal names, and `volume`, `issue`, `pages` for the citation. `doi` accepts an identifier or a DOI URL. Resource fields accept HTTPS links or filenames next to the entry; leave unused fields empty. `researchgate: search` explicitly requests a DOI search instead of a direct link.
- `content/writing/<slug>/index.md`: title, date, category, `language: en` or `language: zh-Hans`, then Markdown. The first published post enables the archive and feed. The homepage lists up to three recent posts. Keep folder names stable to preserve URLs. Put image files next to `index.md`; add `{.wide}` directly under an image to use the wide layout. Equations use `$…$` or `$$` on their own lines. Add `{caption="…"}` under a Markdown table for an optional caption.

**Privacy:** Keep private material in a local `drafts/` folder at the repository root, outside `content/` and `static/`. This folder is ignored by Git and Hugo. `draft: true` controls site generation only. Text, attachments and Git history in a public repository are public, even if the page is not rendered. Do not commit confidential work.

## Local preview

Use [Hugo](https://gohugo.io/installation/) 0.173.2 and Python 3. From this repository root:

```sh
# Optional: generate templates for material safe to put in this repository.
hugo new content content/writing/my-post/index.md --kind writing
hugo new content content/research/my-paper/index.md --kind research
hugo server -D --renderToMemory
```

Set `draft: false` and check the date before publishing. A future date requires a new build when that day arrives. To check a clean production build or create a double-clickable local copy, respectively:

```sh
hugo --environment production --cleanDestinationDir --panicOnWarning
python3 scripts/check.py public
HUGO_RELATIVEURLS=true hugo --environment offline --cleanDestinationDir
```

`public/` is disposable. Never edit or commit it. For publishing, commit the reviewed source files only and push `main`.

## GitHub Pages

Choose **Settings → Pages → Source → GitHub Actions**. The `Publish site` workflow checks pull requests, then builds and deploys changes on `main` only in the intended repository. It verifies the Hugo download, checks generated links and the configured site URL, and publishes the generated directory, not the source tree. To rerun a deployment use **Actions → Publish site → Run workflow** on `main`. Revert a bad commit and push the revert to roll back.

## Assets

The locally hosted Inter, Source Serif 4, Noto Serif SC, Source Code Pro and STIX Two Math files include their OFL notices in `static/fonts/`. The GitHub, DOI and ResearchGate icons are from [Simple Icons](https://github.com/simple-icons/simple-icons) (CC0; trademarks belong to their owners).
