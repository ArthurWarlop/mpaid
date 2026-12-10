# SCMI30-IITRPR smartphone images

<!-- generated:header -->
| | |
|---|---|
| Registry id | `scmi30-iitrpr` |
| URL | <https://www.kaggle.com/datasets/goyalpuneet/sci30iitrpr> |
| Version | Kaggle v2 (2024-02-08) |
| License and terms | CC-BY-NC-ND-4.0 (flags: non-commercial, custom) |
| Gating | click-through |
| Size | 35.6 GB in total; fetched 1,500 'Random' images, 6.11 GB |
<!-- /generated -->

## Composition

A source-camera identification dataset (IIT Ropar): photos from 30 smartphones of 2020-23, from the
Samsung Galaxy S20+ to the iPhone 15. MPAID fetches 50 photos of the 'Random' category (everyday
objects, rooms and landscapes) from each phone, 1,500 in all (seed 0,
`scripts/sources/scmi30-iitrpr.txt`), as the phones wrote them.

## Shortcuts and biases

Camera JPEGs with full EXIF, at each phone's native resolution (from 1,800 x 4,000 to 8,192 x
6,144 in a decoded sample of 90; portrait and landscape). Recent phone pipelines (multi-frame
merging, sharpening, AI scene modes) are exactly what can look generated, so this slice measures
false positives. Every phone gives 50 photos, but brands are not balanced: 7 of the 30 phones are
Samsungs and 5 are iPhones.

## Contamination

None known.

## Labels

All real (category `phone-photo`).

## Use in MPAID

The phone-photo slice of benchmark 2.0.0, with the Wikimedia Commons phone photos: false-positive
rate on recent smartphone pipelines. Splits are assigned when the 2.0.0 manifest is built, after
the face filter (`docs/datasets/faces.md`).

## Personal data

'Random' photos show objects and places, but people can appear; photos with a detected face are
excluded from every split (`CLAUDE.md` rule 9). The license is CC BY-NC-ND: no degraded copy is
ever redistributed.

<!-- generated:numbers -->
_Numbers are generated once the dataset has a manifest (benchmark 2.0.0)._
<!-- /generated -->
