# RAISE-1k

<!-- generated:header -->
| | |
|---|---|
| Registry id | `raise-1k` |
| URL | <https://loki.disi.unitn.it/RAISE/download.html> |
| Version | RAISE-1k package (CSV of 1,000 NEF/TIFF URLs, read 2026-12-04) |
| License and terms | RAISE license: scientific and non-commercial use only (flags: non-commercial, research-only, custom) |
| Gating | click-through |
| Size | 22.87 GB as TIFF (17.4 GB as NEF), 1,000 images |
<!-- /generated -->

## Composition

The 1,000-image subset of RAISE, a raw image dataset for digital forensics (University of Trento,
2015): uncompressed TIFFs developed from Nikon NEF raws, 2011-14. Three cameras: Nikon D7000 (729,
4,928 x 3,264), D90 (263, 4,288 x 2,848) and D40 (8, 3,008 x 2,000). The publishers' scene tags:
outdoor 842, landscape 300, buildings 292, indoor 158, people 141, nature 131, objects 128.

## Shortcuts and biases

Very large uncompressed 8-bit TIFFs, no JPEG history at all, and a few camera models: all easy to
tell from any fake set. They are the real half of Synthbuster, whose fakes were made from them, so
the pair measures content-matched detection only after the clean track removes format and size.

## Contamination

The Community Forensics evaluation set and Synthbuster use RAISE reals; detectors fitted on
Synthbuster or on Community Forensics have seen these photos.

## Labels

All real (category `camera-original`).

## Use in MPAID

A seen real source of the main pool since benchmark 2.0.0: high-quality camera photos, in every
split, after the face filter (`docs/datasets/faces.md`). Synthbuster's fakes were made from these
photos, and its file names say which. A group never mixes real and fake images, so a photo and its
fakes can still land in different splits; the pictures share a subject, not pixels.

## Personal data

The download form's `RAISE_1k.csv` holds the photographers' names and EXIF; it stays in the data
root, is never committed, and only its SHA-256 is pinned. Photos with a detected face are excluded
from every split (`CLAUDE.md` rule 9).

<!-- generated:numbers -->
_Numbers are generated once the dataset has a manifest (benchmark 2.0.0)._
<!-- /generated -->
