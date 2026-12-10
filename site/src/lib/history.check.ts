// Run with: pnpm check:log
import assert from 'node:assert/strict';
import { parseHistory } from './history.ts';

const sample = `# History

## Not an entry: above the marker

<!-- entries:start -->

## 2026-12-06: Nym code shard follows the newest release

Body text.

## 2026-11-30: Per-modality tracks in retrieval-indexer v0.6.1

## 2026-12-13: The \`smolmix\` [docs](https://example.com) page
`;

const entries = parseHistory(sample);
assert.equal(entries.length, 3);
// Sorted newest first, whatever the order in the file.
assert.deepEqual(entries[0], {
  date: '2026-12-13',
  title: 'The smolmix docs page',
  url: 'https://github.com/mfahampshire/mfahampshire/blob/main/HISTORY.md#2026-12-13-the-smolmix-docs-page',
});
assert.deepEqual(entries[1], {
  date: '2026-12-06',
  title: 'Nym code shard follows the newest release',
  url: 'https://github.com/mfahampshire/mfahampshire/blob/main/HISTORY.md#2026-12-06-nym-code-shard-follows-the-newest-release',
});
assert.ok(entries[2].url.endsWith('#2026-11-30-per-modality-tracks-in-retrieval-indexer-v061'));
assert.throws(() => parseHistory('## 2026-01-01: no marker'), /marker/);

console.log('history parser: ok');
