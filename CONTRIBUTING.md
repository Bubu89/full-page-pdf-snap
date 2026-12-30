# Contributing

Thanks for looking. Small contributions are welcome: a translation, a test, a
clearer sentence, a report from a device the maintainer does not own.

By contributing you agree that your work is published under the
[MIT license](LICENSE) of this repository.

## Read this first: which version the source shows

This repository shows the extension source of **version 2.44.0**. The packages
in the Firefox and Chrome stores are newer (2.73.0 as of 30 December 2026). For
you this means:

- **Translations, documentation, tests and device reports** are the contributions
  that carry over best.
- **Code changes** are carried over to the newer version by hand. Please open an
  issue before you start, so you do not fix something the store version already
  handles.

## Set up

You need [Node.js](https://nodejs.org/) (tested with version 20), Python 3 and
Firefox. There is nothing to install with npm; the extension is plain JavaScript
without a bundler.

```bash
git clone https://github.com/Bubu89/full-page-pdf-snap.git
cd full-page-pdf-snap
```

### Load it in Firefox

1. Open `about:debugging#/runtime/this-firefox`.
2. Choose **Load Temporary Add-on…** and select `manifest.json` in the root folder.
3. After a change, press **Reload** on the same page.

A temporary add-on disappears when Firefox closes. The root folder is the Firefox
version; `chrome-mv3/` is the Chrome version.

### Package it

With [web-ext](https://extensionworkshop.com/documentation/develop/getting-started-with-web-ext/)
installed:

```bash
web-ext lint
web-ext build --overwrite-dest
```

On 30 December 2026 the lint run reported 0 errors. It does list warnings and
notices, partly because it also reads the website and script files here.

## Test

```bash
node --test tests/*.mjs
python3 tools/sprachen-pruefen.py
```

Two of the 47 tests are red before you change anything (30 December 2026): "Beide
Fassungen tragen dieselben Funktionen" and "Ladekette des Hintergrunddienstes".
The workflow on GitHub is red as well, from an earlier check that concerns the
website. Neither counts against your pull request; please just add no new failures.

## Add a translation

The interface has 170 texts and comes in English, German, Spanish, French,
Italian, Japanese, Brazilian Portuguese, Russian and Simplified Chinese.

For a new language, here Dutch (`nl`):

1. Copy `_locales/en/messages.json` to `_locales/nl/messages.json`.
2. Translate the `message` values only. Keep the keys, and keep placeholders such
   as `$1` exactly as they are.
3. Copy the finished file to `chrome-mv3/_locales/nl/messages.json`.
4. Add `<option value="nl">Nederlands</option>` to the `uiLanguage` list in
   `options.html` and in `chrome-mv3/options.html`.
5. Rebuild the generated tables and check:

   ```bash
   python3 build-i18n-data.py
   python3 tools/sprachen-pruefen.py
   node --test tests/i18n.test.mjs
   ```

Commit the two regenerated `i18n-data.js` files too. The i18n test fails if any
text is identical to English. If a word really is the same in your language, name its
key in the pull request; the maintainer adds it to the exception list in
`tests/i18n.test.mjs`. Please do not run `chrome-mv3/port.py` for a
translation; it rewrites files that have nothing to do with it.

The store version has a few more texts than this repository. The maintainer adds
those and asks you in the pull request if a wording is unclear.

Corrections to an existing translation are just as useful. You do not need all the
steps for that: name the key and your wording in an issue.

## Style

- Match the file you are editing. Code comments are mostly German and explain
  *why*; English comments are fine.
- One topic per pull request.
- A figure needs a method and a date. If it cannot be repeated, leave it out.
- No new permissions, no analytics, no new network requests without an issue first.

[AGENTS.md](AGENTS.md) (in German) has the detailed rules for the measurements, the
website and AI agents. AI-assisted contributions are welcome if you have checked the
result yourself and say so in the pull request.

## Conduct and security

Please follow the [code of conduct](CODE_OF_CONDUCT.md). Report vulnerabilities
privately, as described in [SECURITY.md](SECURITY.md).
