---
title: Colophon
description: How this site is made and kept current.
---

I build this site the way I build knowledge bases: the text lives in typed records, the pages are views of those records, and scripts check the records before anything goes out. Not all of that exists yet. This page lists only what runs today, and I add a line when the next part lands.

## Records

Each piece of text on the site is a Markdown file in `site/src/copy/`. Each throughline on the home page is one file. A schema checks its fields when the site builds, so a missing title or a malformed link stops the build.

## The log

Each Monday at 06:00 UTC, a GitHub workflow collects the pull requests that I merged in public `nymtech` repositories since the last entry. A model (Claude Opus 5.5) writes the entry. Then a script checks the output before it writes `HISTORY.md`:

- A link to a pull request must be one of those merged pull requests.
- Any other link must come from the inputs, and it must return 200 with no redirect.
- The text must not name a private project.

If the output fails the checks twice, the run stops and writes nothing. The site reads `HISTORY.md` when it builds.

## One repository

The GitHub profile README, the log and this site are in one repository, [mfahampshire/mfahampshire](https://github.com/mfahampshire/mfahampshire). The next step is for the README and the site to read the same records, so that each text has one source.

## The background

The moving background is a small canvas script. It draws smooth noise and dithers it to three tones. The `/fidget` button in the top bar changes the pattern, the colours and the speed, and your browser keeps your choice. If your system asks for reduced motion, the script draws one frame and stops.

## Build

[Astro](https://astro.build) builds the pages. The type is [Rethink Sans](https://fontsource.org/fonts/rethink-sans), served from this site.
