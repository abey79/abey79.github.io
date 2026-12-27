# AGENTS.md

Source of [bylr.info](https://bylr.info), a personal blog built with [Hugo](https://gohugo.io) and the PaperMod theme.

## Build and preview

- Clone with submodules: `git submodule update --init`. The PaperMod theme is a submodule; don't edit it in place.
- [pixi](https://pixi.sh) provides the pinned Hugo version, locally and in CI. Don't use a system-wide Hugo.
- Preview, including drafts and future articles: `pixi run serve`
- Production build, same as CI: `pixi run build`. There are no other tests or linters.
- New article: `pixi run hugo new articles/my-article.md`
- To upgrade, bump Hugo in `pixi.toml` and PaperMod together, then compare the site before and after. The files in `layouts/` override theme templates, so check them against the new theme version.
- Output goes to `public/`, which is git-ignored except for `public/CNAME`. Don't delete that file: it sets the custom domain on every deploy.

## Deployment

Pushing to `main` publishes the site: GitHub Actions builds it and pushes the result to `gh-pages`, which GitHub Pages serves. Never edit `gh-pages` by hand. Pull requests run the build but skip the deploy step.

Pull requests from branches of this repository also get a public preview on Cloudflare Pages, linked in a comment. Previews include future-dated articles, but leave out drafts, comments and analytics. They need the `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` Actions secrets, and are skipped without the token.

## Layout

- `content/articles/`: articles, either `name.md` or a page bundle (`name/index.md` with its images alongside).
- `static/`: files served from the site root. Articles that aren't bundles keep their images in `static/<article>/`.
- `layouts/`: theme overrides (comments, analytics, KaTeX, post metadata) and shortcodes.
- `assets/social-card/`: background and fonts of the link preview images (`og:image`), which `layouts/_partials/social-card.html` generates for pages without a `cover` or other image of their own. `graphics/social-card/background.py` draws the background. To check them, paste a page of the pull request preview into a link preview checker.
- `assets/css/extended/`: CSS customisations (`overrides.css`) and code highlighting colours (`chroma.css`).
- `graphics/`: source files for banners and figures. Not part of the site, often large, and mostly untracked on purpose; don't add them to commits.

## Writing articles

- URLs are `/articles/:year/:month/:day/:slug/`. **Don't change the `date`, `slug`, or slug-less `title` of a published article**: it breaks links and detaches its comments, which utterances matches by path. For updates, set `lastmod`.
- Set an explicit `slug`, and reuse existing tags where possible.
- Keep unfinished work at `draft: true`. Anything on `main` without it gets published, unless its date is in the future.
- Set `math: true` to load KaTeX.
- Link to other articles with `{{< relref "file.md" >}}`, not hard-coded URLs.
- Local shortcodes: `img` (sized and aligned images), `extract` (block quotes, used for release notes), `center`, `katex`, `video` (from the page bundle).
- Articles are written in the author's own voice. Fix typos and dead links, but don't rewrite prose unless asked.
- For a dead link, prefer the page's new address, then a Wayback Machine copy from around the article's date.
