# Changelog

All notable changes to Kiraify Card Studio are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.7.0-preview.4] - 2026-12-19

### Added

- Keep all front text below the picture with `--composition caption`.
  Choose a signature, photo caption, crest or ticket, and adjust the image
  share, divider and framing. Unpinned splits adapt to longer text.
- Recognize soft lower edges on high-resolution waist portraits.
- Choose from 34 shared front compositions independently of the 14 general
  design grammars. Both orientations have dedicated frames. Use
  `grammars --composition triptych` to inspect a layout, or
  `compose --composition edition` to replay the previous preset.
- Rework all 14 general grammars for landscape and portrait cards with editable
  motifs, six reverse layouts and independent legibility checks for each face.
  Customize display lettering with `--masthead` or compare with `--classic`.
- Render normalized polygon vertices in portable proofs for layered scenery.
- Choose compositions from a theme and subject geometry. Vinyl, prism, botanical
  and moonlit designs bring each of the two catalogs to fourteen.
- Assign holographic, glass, specular or depth blur effects to V2 artwork.
  Check both tilted proofs and the unchanged, zero-tilt baseline.

## [2.6.0] - 2026-12-19

### Added

- Export editable designs as V2 `.kiraify` drafts with `layers`. Inspect the base,
  thumbnail and tilted views, and check the zero-tilt render against the source.
- Use `materials`, `print-card` and `print-sheet` to compare seven print
  treatments and ten two-sided compositions from one transparent illustration.
- Rebuild six illustrated examples offline with `print-example`. The package
  includes the fictional characters, crop settings and sample profiles.
- Prepare private template payloads with `print-draft`. Both faces share one
  replaceable image. Foreground decorations move independently, and the final
  sample filenames are synchronized with the editable fields.

### Fixed

- Run the portable renderer test matrix on Ubuntu 24.04, which provides a
  Python 3.9 build. Keep Python 3.11 and 3.13 coverage.
- Handle OpenCV installations without cascade support in face detection.

## [2.5.0] - 2026-12-05

### Added

- `font-sources` and `fetch-fonts` in `card_studio.py`. `font-sources` lists the
  upstream project, publisher, and direct download for every portable font;
  `fetch-fonts` installs the optional full Noto Sans SC, Noto Serif SC,
  Noto Sans JP, and Noto Sans KR builds into a local cache. Downloads are
  pinned by exact size and SHA-256, written atomically, and stored next to the
  bundled upstream OFL notice. `KIRAIFY_FONT_CACHE` overrides the cache
  directory. Measurement, layout checks, and PNG rendering all read the cached
  file, so rendering stays offline.
- `references/font-sources.md` with the upstream download table and install
  steps, and `references/typography.md` covering the bundled font catalog.
- `pyproject.toml` with a ruff configuration. `target-version = "py39"` makes
  linting reject syntax and stdlib usage that would break the Python floor the
  READMEs and `SKILL.md` promise.
- `lint` job in CI, running ruff 0.17.6.
- `package` job in CI. It packages the real Skill folder in both formats and
  validates the plugin archive. `test_package_skill.py` only exercises a
  synthetic `test-card`, so the real palette and manifest checks previously
  never ran before release.
- `release.yml`. Pushing a `v*` tag builds both ZIPs from that tag, refuses to
  publish a tag whose Skill source tree is incomplete or whose name disagrees
  with the plugin manifest version, creates the release when it does not exist
  yet, and uploads the assets. This replaces hand-uploaded assets, which could
  drift from the tagged source.
- CI now verifies the promised Python 3.9 floor alongside 3.11 and 3.13, and
  prints `doctor` output so the resolved dependency versions are visible in the
  run log. Python 3.9 resolves to Pillow 11.3 / numpy 2.0 rather than the 3.11
  set, so it is tested rather than assumed.

### Changed

- `doctor` reports the OpenCV version and the list of verified vendor wheels.
  OpenCV is optional — its absence downgrades face detection and QR decoding —
  so its version is now visible instead of only its presence. The QR encoder
  version comes from package metadata rather than a hardcoded string.
- Bundled wheels are loaded from a pinned allowlist with size and SHA-256
  verification. The previous `glob('*.whl')` added every wheel in
  `assets/vendor` to the front of `sys.path`, which shadowed any installed
  package of the same name.
- Split `references/design-system.md`, which carried nine topics in one 21 KB
  file and so defeated the "read only what you need" rule `SKILL.md` sets out.
  The file now covers templates, type scale, and decoration; the rest moved to
  `palettes.md`, `qr.md`, `typography.md`, `editing.md`, and
  `layout-review.md`, each with links back to the others.
- Rewrote `SKILL.md` for density without dropping any constraint. Long
  sentences carrying several rules became short lists under topic headings;
  the average line dropped from 137 to 61 characters and the longest from 751
  to 422.
- `typography.md` no longer repeats the install procedure. It states which
  fonts ship and when to download more, then links to `font-sources.md`, which
  is the single source for the upstream table, licences, and install steps.
  The patch example for swapping a name font moved out of the download section
  into its own `换字` heading, where it belongs.

### Fixed

- Removed dead code in `package_skill.py` that looked for
  `backend/code/services/portrait_blocks.py` three directories above the Skill.
  The file ships inside `scripts/`, so the branch was unreachable; if the
  bundled copy were ever removed, packaging would have failed with a
  misleading "shared portrait-blocks script is missing" error.
- Removed an unused `font_for` import from `card_studio.py`.
- `test_card_studio.py` no longer calls the deprecated `Image.getdata()`.
  `get_flattened_data()` is not available in Pillow 11.3, which is what
  Python 3.9 resolves to, so the assertion now uses `getcolors()`.

## [2.4.1] - 2026-12-03

### Changed

- The Skill source is licensed Apache-2.0. `LICENSE` and `NOTICE` ship inside
  the ZIP. Earlier distributions under MIT retain their previous terms.
- The README is available in English, Simplified Chinese, Traditional Chinese,
  Japanese, and Korean.

## [2.4.0] - 2026-12-03

First public release. Design, recreate, and edit two-sided business cards from
a brief, assets, or a reference image; export editable `json_card_v1` and PNGs
for both sides. Local design, preview, and export work without a Kiraify
account.

[Unreleased]: https://github.com/kiraify-tech/card-studio/compare/v2.7.0-preview.4...HEAD
[2.7.0-preview.4]: https://github.com/kiraify-tech/card-studio/compare/v2.6.0...v2.7.0-preview.4
[2.6.0]: https://github.com/kiraify-tech/card-studio/compare/v2.5.0...v2.6.0
[2.5.0]: https://github.com/kiraify-tech/card-studio/compare/v2.4.1...v2.5.0
[2.4.1]: https://github.com/kiraify-tech/card-studio/compare/v2.4.0...v2.4.1
[2.4.0]: https://github.com/kiraify-tech/card-studio/releases/tag/v2.4.0
