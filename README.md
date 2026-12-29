# Sarris Lab website

The website of the Sarris Lab, [sarrislab.gr](https://sarrislab.gr):
Microbiology and Host-Microbe Interactions Lab at IMBB FORTH & Dept. of Biology,
University of Crete.

The whole site lives in this repository as plain text files and pictures.
GitHub turns them into the website by itself. **There is nothing to install.**
When a file on the `main` branch changes, the public website follows a minute
or two later.

## How to change something

**The easy way: ask a coding agent.** Open this repository on github.com,
start your coding agent (GitHub Copilot, Claude, Codex, ...) and describe the
change in your own words. For example:

- "Add Maria Papadaki to the People page as a PhD candidate working on
  plant-microbe signalling. Her photo is `maria.jpg`, which I uploaded to
  `assets/images/people/`."
- "Add this paper to the publications list: https://doi.org/10.1234/example"
- "Nikos has left the lab. Move him to Previous members."
- "Add the BIOEXAMPLE project to the Funding page: Horizon Europe, 2027-2030,
  coordinated by IMBB."

The agent reads [AGENTS.md](AGENTS.md), which tells it how this site works, and
prepares a *pull request*: a proposed change you can look at before accepting
it. Wait for the green tick next to "Check site", then press **Merge**.
(If GitHub shows the check as "waiting for approval", press
**Approve and run workflows** first.)

**By hand, in the browser.** Open the file (see the table below), click the
pencil icon, change the text and press **Commit changes**. To add pictures,
open the folder and choose **Add file > Upload files**.

## Where is what

| To change... | open... |
| --- | --- |
| Home page text and the picture tiles | `pages/home.md` |
| Current lab members | `_data/people.yml` |
| Previous members | `pages/people.md` |
| Group photos at the top of People | upload to `assets/images/people/group/` |
| Research page | `pages/research.md` |
| List of all publications | `pages/publications.md` |
| Highlighted publications (the cards) | `_data/selected_publications.yml` |
| Funding page | `pages/funding.md` |
| About page (information, map, teaching) | `pages/about.md` |
| Lab photo gallery | upload to `assets/images/about/lab-photos/` |
| Menu at the top | `_data/navigation.yml` |
| Site name, tagline, footer | `_config.yml` |
| Colours and fonts | `assets/css/style.css` |

Each of these files starts with a short note that explains how to edit it.

## A few things worth knowing

- **Text is written in Markdown**: `**bold**`, `*italic*`,
  `[link text](https://address)`, `## Heading`. Leave an empty line between
  paragraphs.
- **Photos**: use simple file names without spaces or Greek letters
  (`maria-papadaki.jpg`). If you can, shrink photos to about 1600 pixels wide
  before uploading; phone originals are very large and slow the site down.
- **The gallery and the slideshow fill themselves** from their folders.
  Photos are sorted by file name with the latest first, so a name that starts
  with the date (`2027-05-18-field-trip.jpg`) puts a new photo at the front.
- **Spaces at the start of a line matter** in `_data/` files and in the block
  between the two `---` lines at the top of a page. The safest way to add an
  entry is to copy an existing one and change its text.

## If something goes wrong

Every change is checked automatically ("Check site"). A red cross means a
mistake was found, most often a mistyped picture name or a line that lost its
leading spaces. Click the red cross and read the lines marked *Error*, or ask
your coding agent: "the Check site run failed, please fix it".

A mistake cannot take the website down: if GitHub cannot build the new
version, the previous version simply stays online. Every earlier version of
every file is kept under **History**, and any change can be undone with
**Revert**.

## Going live (one-time steps)

The site was moved here from WordPress.com. To publish it:

1. **Switch on GitHub Pages.** In this repository: *Settings > Pages >
   Build and deployment*. Source: **Deploy from a branch**; branch: **main**,
   folder: **/ (root)**; Save.
   Note: publishing from a *private* repository needs a paid GitHub plan (Pro,
   Team or Enterprise). On a free account, either upgrade or make the
   repository public. The published website is public in both cases.
2. **Look at the preview.** After a minute or two the site appears at
   `https://savvas-paragkamian.github.io/sarrislab-gr/`. Click through every
   page.
3. **Connect the domain.** In *Settings > Pages > Custom domain* enter
   `sarrislab.gr` and Save. Then change the DNS records of the domain, which
   are currently managed at WordPress.com, as described in GitHub's guide to
   [managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site):
   - four `A` records for `sarrislab.gr` pointing to `185.199.108.153`,
     `185.199.109.153`, `185.199.110.153` and `185.199.111.153`
     (replacing the WordPress ones);
   - a `CNAME` record for `www` pointing to `savvas-paragkamian.github.io`.
4. **Switch on HTTPS.** When GitHub shows the domain check as passed (it can
   take up to a day), tick **Enforce HTTPS** on the same settings page.
5. **Close WordPress last.** Keep the WordPress site until the new one has
   been online for a while, and keep the *domain registration* itself renewed
   even after the WordPress plan ends. Before closing it, download an export
   of its content and media library: this repository holds web-sized copies
   of the photos, not the full-resolution originals, and the long biographies
   of the old `/members/` page were not carried over.

The old address `/members/` forwards to `/people/`; all other page addresses
are unchanged, so existing links and search results keep working.

## For the technically curious

- The site is built with [Jekyll](https://jekyllrb.com) exactly as provided by
  GitHub Pages: no Gemfile, no npm, no custom plugins.
- Layout: `_layouts/default.html`. Building blocks that pages can insert
  (people grid, tiles, publication cards, gallery, slideshow, map):
  `_includes/`. All styling: `assets/css/style.css`.
- The organisation (Markdown pages in `pages/`, lists in `_data/*.yml`,
  a navigation file) follows the conventions of the
  [Petridish](https://github.com/peterdesmet/petridish) theme for research
  websites, without depending on it.
- To build and check the site on your own computer (needs Docker or Podman):
  `./scripts/build.sh --serve`, then open http://localhost:4000.
- Fonts: [Jost](https://fonts.google.com/specimen/Jost) and
  [Nunito](https://fonts.google.com/specimen/Nunito), SIL Open Font License
  (see `assets/fonts/`). Map: © OpenStreetMap contributors.
