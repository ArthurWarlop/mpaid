# WikiArt

<!-- generated:header -->
<!-- /generated -->

## Composition

1,600 images (chosen by the SHA-256 of their position) from 2 of the 72 shards of the Hugging Face
copy of WikiArt: 81,444 paintings, drawings and prints by 129 artists, with style and genre labels.

## Shortcuts and biases

JPEGs of scans and photos of artworks, mostly Western painting from the Renaissance to the late 20th
century. Little digital art, which DomainNet's clipart covers better.

## Contamination

None recorded. WikiArt is widely used, so some detectors may have seen it as real art.

## Labels

All real (category `human-art`): made by people before image generators existed.

## Use in MPAID

A hard-negative set for `val` and `test_sealed` only, since benchmark 2.0.0: the false-positive rate
on art from a source that no fit sees ([DomainNet](domainnet-art.md)'s art is in `calib`).

## Personal data

Artworks, not photos; portraits depict people as painted. The README allows non-commercial research
only, and recent works are under their authors' copyright, so nothing is re-hosted.

<!-- generated:numbers -->
<!-- /generated -->
