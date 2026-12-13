---
title: Colophon
description: How this site is made and kept current.
---

I build this site the way I build knowledge bases: the text lives in typed records, the pages are views of those records, and scripts check the records before anything goes out. Not all of that exists yet. This page lists only what runs today, and I add a line when the next part lands.

## Records

The prose on the site is in Markdown files in `site/src/copy/`. Each throughline on the home page is one file. A schema checks its fields when the site builds, so a missing title or a malformed `href` stops the build.

## The log

Each Monday at 06:00 UTC, a GitHub workflow collects my pull requests that were merged in public repositories since the last entry. Work that I push without a pull request does not appear. If there are none, the run stops. If there are some, an agent writes the entry. Then a script checks the output before it writes `HISTORY.md`:

- A link to a pull request must be one of my merged pull requests from the last year.
- Any other link must be a nym.com/docs page or a page in one of those repositories, and it must return 200 with no redirect.
- The text must not contain a name from a list of private projects.

If the output fails the checks twice, the run stops and writes nothing. The site reads `HISTORY.md` from the same repository when it builds, so each push to `main` deploys the newest entry.

## One repository

The GitHub profile README, the log and this site are in one repository, [mfahampshire/mfahampshire](https://github.com/mfahampshire/mfahampshire). The text at the top of the README comes from the same Markdown files as this site. When I push a change to them, a workflow writes the README again, so each text has one source. Three times a week, another workflow checks that text. It keeps an issue open while a link fails, a claim is no longer true, or a public repository of mine has new pushes and the text does not mention it.

## The background

The moving background is a small canvas script. It draws smooth noise and dithers it to three tones. The `/fidget` button in the top bar changes the pattern, the colours and the speed, and your browser keeps your choice. If your system asks for reduced motion, the script draws one frame and stops.

## Build

[Astro](https://astro.build) builds the pages. The type is [Rethink Sans](https://fontsource.org/fonts/rethink-sans), served from this site.
