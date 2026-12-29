# Instructions for coding agents

This repository is the website of the Sarris Lab (https://sarrislab.gr), a
microbiology research lab. It is a small Jekyll site that **GitHub Pages builds
and publishes by itself** from the `main` branch.

The people who ask you for changes are researchers, not programmers. They will
describe what they want in everyday language ("add our new PhD student", "we
published a paper"), usually from github.com, and they review your pull request
by reading it, not by running code. Two things follow from that:

- **Keep the site as simple as it is.** The lab must be able to open any file
  and understand it. Do not add build tools, package managers, JavaScript
  frameworks, CSS preprocessors, extra plugins or new folders to solve a
  content request. If a request seems to need one, say so and propose the
  simplest alternative instead.
- **Explain your change in plain language.** In the pull request, say which
  page changed and what a visitor will now see. Avoid jargon.

## Where things live

Content requests almost always touch only `pages/`, `_data/` and `assets/images/`.

| What the visitor sees | File to edit |
| --- | --- |
| Home: intro text and picture tiles | `pages/home.md` (tiles are listed at the top of the file) |
| People: current members | `_data/people.yml` |
| People: previous members, group-photo slideshow | `pages/people.md`, photos in `assets/images/people/group/` |
| Research | `pages/research.md` |
| Publications: full numbered list | `pages/publications.md` |
| Publications: highlighted cards | `_data/selected_publications.yml` |
| Funding | `pages/funding.md` |
| About: text, map, teaching | `pages/about.md` |
| About: lab photo gallery | photos in `assets/images/about/lab-photos/` (no text file to edit) |
| Menu at the top | `_data/navigation.yml` |
| Site name, tagline, footer lines | `_config.yml` (top part) |
| Colours, fonts, spacing | `assets/css/style.css` (section 1 holds the colours and fonts) |
| Page frame (header, footer) | `_layouts/default.html` |
| Building blocks used inside pages | `_includes/*.html` |

Every data file and include starts with a comment that explains its fields.
Read it before editing.

## Common requests

**Add a lab member.** Add a block to `_data/people.yml` at the position where
the person should appear (the file order is the page order). Save the photo as
`assets/images/people/firstname-lastname.jpg`. Photos are cropped to a square
around their centre, so a roughly square portrait works best. Without a photo
the lab logo is shown.

**Someone leaves the lab.** Remove their block from `_data/people.yml`, delete
their photo, and add a line `- **Name** *(Role)*` to the "Previous members"
list in `pages/people.md`. Ask where in the list it should go if that is not
stated; the existing list is not alphabetical.

**Add a publication.** Add one line at the **top** of the list in
`pages/publications.md`. Every line starts with `1.` because the site numbers
the list automatically, counting down from the newest. Follow the citation style
of the neighbouring entries, wrap the DOI address in `<` and `>`, and put
species names in `*asterisks*`. Leave the `{: reversed="reversed"}` line at the
end of the list in place: it produces the countdown numbering.

**Highlight a publication.** Add a block to `_data/selected_publications.yml`.
Without an `image:` line the card is drawn from the text fields, which is the
easy route. The six existing cards use ready-made pictures the lab designed;
leave those as they are unless asked.

**Add a funded project.** Copy a block in `pages/funding.md` (a `###` heading
plus three short paragraphs) and place the new one at the top.

**Add photos.** Put them in `assets/images/about/lab-photos/` (gallery) or
`assets/images/people/group/` (slideshow). Both folders are displayed
automatically, sorted by file name in reverse, so higher numbers and later
dates come first. Name new photos starting with the date, for example
`2027-05-18-field-trip.jpg`, and they will appear before the older ones.

**Change text on a page.** Edit the Markdown in `pages/`. Change only what was
asked. The existing wording, including names and their spelling, belongs to
the lab, so do not "tidy up" other text along the way; mention typos you
notice in the pull request instead.

## Writing rules

- **Links and pictures inside the site start with `/`**, for example
  `[People](/people/)` and `![Description](/assets/images/research/figure.jpg)`.
  The layout adds the site's base address, so the same text works on
  sarrislab.gr and on a `github.io` preview address. For that reason do not use
  `relative_url`, `site.baseurl` or full `https://sarrislab.gr/...` addresses in
  `pages/`, `_data/` or `_includes/`. (`_layouts/default.html` is the one place
  that uses `relative_url`, for the header.)
- **Pictures**: lower-case file names with hyphens and no spaces
  (`maria-papadaki.jpg`). The site is case-sensitive, so `Photo.JPG` and
  `photo.jpg` are different files. Resize photos to at most about 1600 pixels
  on the long side and keep them under roughly 500 KB; phone originals of
  several megabytes make the pages slow. Give every picture in a page a short
  description in the square brackets.
- **A picture beside text**: write `{: .left}` or `{: .right}` directly after
  the picture, as in `pages/research.md`. Put the picture before the paragraph
  it should sit next to.
- **YAML files** (`_data/*.yml` and the block between the `---` lines at the top
  of a page) are sensitive to indentation: copy an existing block and keep its
  leading spaces. Put text that contains a colon inside "quotes", or use the
  `description: >` form with the text on the next line.
- **Page addresses are permanent.** Other websites link to `/people/`,
  `/research/`, `/publications/`, `/funding/` and `/about/`. Do not change a
  `permalink`. If a page must move, add a `redirect_from:` entry for the old
  address, as `pages/people.md` does for `/members/`.

## Check your work

Every pull request is checked automatically by the "Check site" workflow
(`.github/workflows/check.yml`): it builds the site with the same software
GitHub Pages uses and fails if a link or picture inside the site is broken, or
if a YAML block has a mistake. Wait for it to turn green; if it is red, read
the error lines, fix the cause and push again.

If Docker or Podman is available you can run the same check yourself:

```bash
./scripts/build.sh            # builds into _site/ and checks links and pictures
./scripts/build.sh --serve    # same, then serves the site at http://localhost:4000
```

If only Python is available, `python3 scripts/check_site.py _site` checks an
already built site. For changes to layout or CSS, look at the result in a
browser at desktop and phone widths before proposing it.

## Design and technical limits

- GitHub Pages builds the site with its own fixed Jekyll version and a fixed
  list of plugins (https://pages.github.com/versions/). Only those work.
  `_config.yml` enables the three in use (`jekyll-seo-tag`, `jekyll-sitemap`,
  `jekyll-redirect-from`). A custom plugin or a newer Jekyll feature will build
  on your machine and then fail on GitHub.
- There is no build step of the lab's own: no Gemfile, no npm, no Sass. The CSS
  is one plain file; the only JavaScript is the dozen lines for the slideshow
  buttons in `_includes/slideshow.html`. Keep it that way.
- Fonts (Jost for headings, Nunito for text) are stored in `assets/fonts/` so
  the site loads nothing from other companies' servers. The map on the About
  page (OpenStreetMap) is the only embedded outside content. Do not add
  trackers, analytics or externally hosted scripts and fonts unless the lab
  explicitly asks for them.
- The design keeps the look of the lab's previous website: dark navy
  background, white headings, mauve accents. When asked for a design change,
  adjust the variables at the top of `assets/css/style.css` first.
- Files and folders listed under `exclude:` in `_config.yml` (this file, the
  README, `scripts/`) are not published. If you add another file that is not
  meant for visitors, list it there too.
- A file named `CNAME` in the repository root, if present, connects the site to
  its domain name. Never edit or delete it.
