# Dataset name

| | |
|---|---|
| Registry id | `<id>` |
| URL | |
| Version | |
| License and terms | Redistribution allowed? Non-commercial? Research-only? |
| Gating | none / click-through / approval |
| Size | Download size and number of images |

## Composition

- AI generators (with versions):
- Real-image sources:
- Content types (photos, art, people, scenes, documents, ...):
- Resolutions and formats, per class:

## Shortcuts and biases

Differences between the real and AI images that a detector could exploit instead of real evidence:
file format, JPEG quantization tables, resolution, aspect ratio, EXIF presence, visible watermarks,
borders, captions.

## Contamination

Public detectors known to have trained on this dataset, and how MPAID handles it (excluded from
their numbers, or flagged).

## Labels

How the labels were decided, including edge cases (renders and CGI, AI-upscaled photos, edited
photos).

## Use in MPAID

Splits (train, calib, val, test_sealed, fresh), generator groups (seen, unseen), tracks, and any
images removed (duplicates, personal data).

## Personal data

How we checked that the dataset holds no personal data or photos of private individuals
(`CLAUDE.md` rule 9).

## Checksums

Manifest path and SHA-256.
