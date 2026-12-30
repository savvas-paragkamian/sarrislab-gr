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
| Temporary announcement at the top of the home page | `pages/home.md` |
| Current lab members | `_data/people.yml` |
| Previous members | `pages/people.md` |
| Group photos at the top of People | upload to `assets/images/people/group/` |
| Research page | `pages/research.md` |
| List of all publications, and preprints under review | `pages/publications.md` |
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
  iPhone `.heic` photos do not show on the website: save them as `.jpg` first.
  Phone photos can also contain the place where they were taken, so remove the
  location before uploading, or ask your coding agent to prepare them.
- **The gallery and the slideshow fill themselves** from their folders.
  Photos are sorted by file name with the latest first. In the gallery, start
  the name with the date (`2027-05-18-field-trip.jpg`). In the slideshow,
  use the next number (`group-photo-5.jpg`).
- **An announcement on the home page**, such as a Christmas card, is a single
  picture line in `pages/home.md`. It stays until someone deletes that line.
- **Spaces at the start of a line matter** in `_data/` files and in the block
  between the two `---` lines at the top of a page. The safest way to add an
  entry is to copy an existing one and change its text.
- **The publication list** holds the papers that have P. F. Sarris among the
  authors, newest first. Preprints have their own section, "Preprints under
  review"; once one is published in a journal, move it to the main list.
- **This repository is public.** Anyone can read every file in it, including
  all earlier versions, so only put here what may appear on the website.

## If something goes wrong

Every change is checked automatically ("Check site"). A red cross means a
mistake was found, most often a mistyped picture name or a line that lost its
leading spaces. Click the red cross and read the lines marked *Error*, or ask
your coding agent: "the Check site run failed, please fix it".

A mistake cannot take the website down: if GitHub cannot build the new
version, the previous version simply stays online. Every earlier version of
every file is kept under **History**, and any change can be undone with
**Revert**.

## Where the site lives

- **Publishing.** GitHub Pages publishes the `main` branch (*Settings > Pages*:
  "Deploy from a branch", `main`, `/ (root)`). Under the **Actions** tab every
  change gets a "pages build and deployment" run; when it is green, the change
  is online.
- **Address.** The site is at `https://sarrislab.gr`. Addresses starting with
  `www.` or `http://` forward to it. GitHub issues and renews the security
  (HTTPS) certificate by itself.
- **Domain name.** `sarrislab.gr` is registered at
  [Papaki](https://www.papaki.com), which also runs its DNS (nameservers
  `dns1.papaki.gr` and `dns2.papaki.gr`). Keep the registration renewed there:
  if it lapses, the address stops working.
- **DNS records.** These five records at Papaki point the name to GitHub.
  There is normally no reason to touch them. They are found in the Papaki
  panel under *Domains και Προϊόντα > sarrislab.gr > Domain & DNS >
  Διαμόρφωση DNS > Επεξεργασία ζώνης DNS*.

  | Type | Name | Value |
  | --- | --- | --- |
  | A | *(empty)* | `185.199.108.153` |
  | A | *(empty)* | `185.199.109.153` |
  | A | *(empty)* | `185.199.110.153` |
  | A | *(empty)* | `185.199.111.153` |
  | CNAME | `www` | `savvas-paragkamian.github.io` |

  The last value is the GitHub account that owns this repository, without the
  repository name. It changes only if the repository moves to another account.
- **The file `CNAME`** in this repository tells GitHub which domain the site
  belongs to. Do not edit or delete it.
- **If the browser ever warns about the certificate** of `https://sarrislab.gr`:
  in *Settings > Pages* remove the custom domain and save, enter `sarrislab.gr`
  again and save, and a few minutes later tick **Enforce HTTPS**. This was
  needed once, when the domain moved.
- **History.** The site moved here from WordPress.com in December 2026. The
  old address `/members/` forwards to `/people/`; all other page addresses
  stayed the same. The photos here are web-sized copies, and the long
  biographies of the old members page were not carried over.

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
