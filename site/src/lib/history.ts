import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { slug } from 'github-slugger';

export type LogEntry = {
  date: string;
  title: string;
  url: string;
};

// The site is in site/ of the profile repo, and Astro runs from site/, so the log is one level up.
const HISTORY_FILE = resolve(process.cwd(), '../HISTORY.md');
const HISTORY_PAGE = 'https://github.com/mfahampshire/mfahampshire/blob/main/HISTORY.md';
const START_MARKER = '<!-- entries:start -->';

// Headings are plain text today. Strip links and code marks so the title
// reads cleanly and the slug matches the text GitHub renders.
const plainText = (markdown: string) => markdown.replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/`/g, '');

export function parseHistory(markdown: string): LogEntry[] {
  const start = markdown.indexOf(START_MARKER);
  if (start === -1) throw new Error(`HISTORY.md has no ${START_MARKER} marker`);

  const entries: LogEntry[] = [];
  for (const line of markdown.slice(start).split('\n')) {
    const match = line.trim().match(/^## (\d{4}-\d{2}-\d{2}): (.+)$/);
    if (!match) continue;
    const [, date, rawTitle] = match;
    const title = plainText(rawTitle).trim();
    // GitHub builds the anchor from the whole heading text, date included.
    entries.push({ date, title, url: `${HISTORY_PAGE}#${slug(`${date}: ${title}`)}` });
  }
  if (entries.length === 0) throw new Error('HISTORY.md has no entries after the start marker');
  return entries.sort((a, b) => b.date.localeCompare(a.date));
}

export function readHistory(): LogEntry[] {
  return parseHistory(readFileSync(HISTORY_FILE, 'utf8'));
}
