# Instructions for coding agents

This repository is the website of the Sarris Lab (https://sarrislab.gr), a
microbiology research lab. It is a small Jekyll site that **GitHub Pages builds
and publishes by itself** from the `main` branch. The site is live: whatever
reaches `main` is on the public website a minute or two later. The repository
is public as well, including its history, so commit only what may appear on
the website.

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
| Home: temporary announcement at the top (only at times) | `pages/home.md` |
| People: current members | `_data/people.yml` |
| People: previous members, group-photo slideshow | `pages/people.md`, photos in `assets/images/people/group/` |
| Research | `pages/research.md` |
| Publications: full numbered list | `pages/publications.md` |
| Publications: preprints under review | `pages/publications.md` |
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
their photo, and add a line `- **Name** *(Role, 2025-2026)*` at the **top** of the
"Previous members" list in `pages/people.md`: the most recent leavers come
first. Write the role with capitals like the other lines (`Undergraduate
Student`, `PhD Student`, `Postdoctoral Fellow`). The years are the person's
time in the lab; leave them out if you were not told them, as in the older
lines, and do not guess. When a first name is given
and two members share it, say in the pull request which person you took it
to be.

**Add a publication.** Add one line to the list in `pages/publications.md`,
newest first, so normally at the **top**. Every line starts with `1.` because
the site numbers the list automatically, counting down from the newest. Leave
the `{: reversed="reversed"}` line at the end of the list in place: it
produces the countdown numbering.

- *What belongs on the list.* Papers that have P. F. Sarris among the authors.
  Papers by lab members without him were added once and removed again at the
  lab's request. Preprints go in the separate "Preprints under review" section
  of the same page, and only when the lab asks for them. When a preprint comes
  out in a journal, delete it there and add the journal version to the main
  list. Conference abstracts and patents have not been listed so far. If a
  request would add one of these, do the rest and ask about it in the pull
  request.
- *Take the details from the publisher*, not from memory and not from a Google
  Scholar profile, whose entries are shortened and include preprints. Look the
  DOI up at Crossref (`https://api.crossref.org/works/<DOI>`) for the authors,
  title, journal, volume and pages, and confirm that `https://doi.org/<DOI>`
  opens the paper.
- *Citation style* (APA, the style of most entries in the list): `Family, I. I.,
  Family, I., & Family, I. I. (Year). Title. Journal, volume(issue), pages.
  <https://doi.org/...>`. Write the title in sentence case, but keep the
  capitals of genus, gene and place names and of abbreviations (`Arabidopsis`,
  `WRKY`, `Greece`, `NLR`), and capitalise the first word after a colon. With
  more than 20 authors, list the first 19, then `. . .`, then the last one.
  Put species names in `*asterisks*` and the DOI address between `<` and `>`.

**Highlight a publication.** Add a block to `_data/selected_publications.yml`.
Without an `image:` line the card is drawn from the text fields, which is the
easy route. The six existing cards use ready-made pictures the lab designed;
leave those as they are unless asked.

**Add a funded project.** Copy a block in `pages/funding.md` (a `###` heading
plus three short paragraphs) and place the new one at the top.

**Add photos.** Put them in `assets/images/about/lab-photos/` (gallery) or
`assets/images/people/group/` (slideshow). Both folders are displayed
automatically, sorted by file name in reverse, so the names decide the order:

- *Gallery*: start the name with the date the photo was taken, for example
  `2027-05-18-field-trip.jpg`. Newer photos then come first.
- *Slideshow*: continue the numbering, so after `group-photo-4.jpg` comes
  `group-photo-5.jpg`. Do not start these names with a date: they would be
  shown last.

Keep the older photos when you add new ones. A new group photo can also go on
the People tile of the home page: save a copy about 1200 pixels wide as
`assets/images/home/tile-people-YEAR.jpg` and change the `image:` line of that
tile in `pages/home.md`.

**Put an announcement on the home page.** From time to time the lab shows a
picture, such as a Christmas card, at the top of the home page for a while.
There is no separate section for this: it is one picture line in
`pages/home.md`, just above the large logo picture, ending in
`{: .announcement}`, which keeps it centred and at a sensible size:

```markdown
![Short description](/assets/images/about/lab-photos/2026-12-christmas-card.jpg){: .announcement}
```

To take it down, delete that line and keep the picture file. Nothing removes
an announcement automatically, so say in the pull request that it has to be
taken down later.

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
- **Photos straight from a phone** need two more steps before they are
  committed. Convert iPhone `.heic` files to `.jpg`: most browsers cannot show
  them and the gallery skips them. Remove the hidden photo data (EXIF), which
  often includes the GPS position, after turning the picture upright. Do not
  commit the original files, because the repository's history is public.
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

The automatic check covers links and pictures inside the site only. When you
add or change a link to another website, open it and confirm it shows the
intended page. A status of "200 OK" is not enough: one institute link on this
site once returned 200 while showing a "page not found" notice.

## Publishing and the domain

- **Fetch before you push, and never force-push.** People edit files directly
  on github.com, and GitHub itself commits to `main` when the Pages settings
  change. If the remote has moved, rebase your commit on top of it.
- **After a merge**, GitHub starts a "pages build and deployment" run. When it
  is green the change is online, though a browser may show the old page for up
  to ten minutes.
- **The file `CNAME`** in the repository root holds the site's domain name.
  Never edit or delete it.
- **Leave the custom domain in the Pages settings alone** unless you are asked
  to change it. Removing or changing it, in the web interface or through the
  API, makes GitHub commit "Delete CNAME" and "Create CNAME" to `main` and
  detaches the domain for a moment. Removing it and adding it straight back is
  GitHub's documented fix for a stuck HTTPS certificate, and the only reason
  to do it.
- **The domain's DNS is not in this repository.** `sarrislab.gr` is registered
  at Papaki, which also hosts its DNS records; only someone with the lab's
  Papaki login can change them. The README lists the records. If a request
  needs a DNS change, say exactly which record and let the lab make it.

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
  README, `scripts/`) are not published on the website. If you add another
  file that is not meant for visitors, list it there too. They are still
  readable in the public repository.
