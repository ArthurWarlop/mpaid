# Wikimedia Commons phone photos

<!-- generated:header -->
| | |
|---|---|
| Registry id | `commons-phone-photos` |
| URL | <https://commons.wikimedia.org/wiki/Category:Photographs_by_camera> |
| Version | selection of 2026-12-10 (scripts/sources/commons-phone-photos.txt, with each SHA-1) |
| License and terms | CC0-1.0, CC-BY (2.0, 4.0) or CC-BY-SA (2.0-4.0), per file; attribution in the list (flags: copyleft) |
| Gating | none |
| Size | 1,500 JPEG camera originals, 7.46 GB |
<!-- /generated -->

## Composition

1,500 camera JPEGs from phones of 2023-26, uploaded to Wikimedia Commons by 447 uploaders (451
author names): 500 each from Apple (iPhone 15 to 17e), Google (Pixel 8 to 10a) and Samsung (Galaxy
S23 to S26, Z Flip5-7 and Z Fold5-7). Taken 2023 (112), 2024 (341), 2025 (611) and 2026 (436).
Mostly streets, buildings, landscapes, transport and objects. This is the only source of recent
phone photos with full EXIF, and it is not an established dataset (`CLAUDE.md` rule 9); I decided to
use it on 2026-12-09 (`docs/datasets/download-plan.md`).

## Selection

`scripts/download.py select commons-phone-photos` (`mpaid.data.commons`, seed 0) lists the files of
each brand's "Taken with <phone>" categories, shuffles them, and keeps a file only when:

- it is a JPEG at least 1,500 px on its short side, taken in 2023 or later;
- its EXIF `Make` and `Model` are a 2023-26 phone of that brand;
- its EXIF `Software` tag is the phone's own firmware (an iOS version, Pixel `HDR+`, a Samsung
  build), so no editor wrote the file last: this rule left out about 3,100 files edited in
  Lightroom, Photoshop, DxO, darktable, GIMP or Snapseed, or with no tag;
- its license is CC0, CC BY or CC BY-SA, and it names an author;
- none of its categories suggests AI generation or editing, or people as the subject (portraits,
  selfies, crowds, "Unidentified men", ...);
- its uploader has fewer than 10 kept files, so no photographer dominates.

Commons changes every day, so the rule is not a pin: the list it wrote,
`scripts/sources/commons-phone-photos.txt`, is. It holds each file's URL, size, SHA-1 (checked on
download), model, date, license, license URL, author and title.

## Shortcuts and biases

Camera-size JPEGs straight from the phone, with full EXIF: mostly 12 to 24 megapixels, and 10
Samsung photos of 200 megapixels, too large for MPAID's image loader (left out, see Labels). Phone
pipelines (multi-frame merging, sharpening, scene modes, and on recent phones generative zoom or
object removal in the gallery app) are what can look generated, so this slice measures false
positives. Commons photographers favour buildings, transport and landscapes over everyday snapshots.
Several models have only a handful of photos; the iPhone 15 Pro Max alone has 230.

## Contamination

None known.

## Labels

All real (category `phone-photo`). In-camera processing is part of a real photo; a file whose
metadata says it was made or edited with AI is not. `scripts/ai_label_check.py` runs the `c2pa` and
`unsigned_metadata` passes on every file and lists any such file in
`scripts/sources/commons-phone-photos-ai-labels.txt`; those are left out before any split.

On 2026-12-10 it listed 18 of the 1,500 files, leaving 1,482:

- 4 iPhone photos whose XMP says `compositeWithTrainedAlgorithmicMedia` (an AI edit such as the
  Photos app's Clean Up);
- 4 Pixel photos whose Google C2PA manifest says the same (one also in its XMP);
- 10 Samsung photos of 200 megapixels that the `unsigned_metadata` pass cannot read (Pillow's
  decompression-bomb limit). Their C2PA check is clean, but unchecked is not clean.

193 other files carry a C2PA manifest without an AI declaration (Pixel and Samsung camera
credentials).

## Use in MPAID

The phone-photo slice of `val` and `test_sealed` (benchmark 2.0.0), after the face filter
(`docs/datasets/faces.md`). No fit sees it: the phone photos of `calib` are
[SCMI30-IITRPR](scmi30-iitrpr.md)'s. It is also the seed of the `fresh` set's real photos.

## Personal data

People are not the subject of any kept photo (category filter), but they can appear in street
scenes. Photos with a detected face are excluded from every split. The images stay in the data root
and are never committed, published or redistributed. Authors' names are in the list only because
CC BY and CC BY-SA require attribution.

<!-- generated:numbers -->
_Numbers are generated once the dataset has a manifest (benchmark 2.0.0)._
<!-- /generated -->
