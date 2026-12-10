# Datasheets

One datasheet per downloaded dataset in `registry/datasets.yaml`, named `<id>.md` and started from
[`_template.md`](_template.md). Phase 2 deliverable (`docs/PLAN.md` §4). The header table and the
numbers at the end of each datasheet are generated from the registry and the manifests by
`uv run python scripts/datasheets.py write`; `make test` fails when they are out of date. The rest
is written by hand.

| Role | Datasheets |
|---|---|
| 2025-26 generators | [OpenFake](openfake-core-v2.md), [So-Fake-OOD](so-fake-ood-v3.md), [T2I-CoReBench](t2i-corebench-images.md), [EvalGEN](evalgen.md), [Treasure](treasure-2026.md) |
| 2023-24 generators | [Community Forensics](community-forensics-eval.md), [Synthbuster](synthbuster.md), [GenImage SD 1.4](genimage-sd14-test.md) |
| Robust references | [NTIRE 2026](ntire-2026-robust-aigi.md), [RRDataset](rrdataset.md) |
| Camera and phone reals | [RAISE-1k](raise-1k.md), [SCMI30-IITRPR](scmi30-iitrpr.md), [Commons phone photos](commons-phone-photos.md) |
| Hard negatives | [HDR+](hdrplus-final.md), [FiveK](mit-adobe-fivek.md), [DomainNet art](domainnet-art.md), [Hypersim](hypersim.md), [Rico](rico.md), [RVL-CDIP](rvl-cdip-redact.md) |

Batch C datasets get their datasheets when they are downloaded (AIGI-26 is still to come). Their
numbers are generated once they have a manifest (benchmark 2.0.0).

Pipeline pages: [`manifests.md`](manifests.md), [`dedupe.md`](dedupe.md), [`faces.md`](faces.md),
[`splits.md`](splits.md), [`split-stats.md`](split-stats.md), [`tracks.md`](tracks.md), [`leakage.md`](leakage.md). The download plan,
with sizes, licenses and what each set is for, is [`download-plan.md`](download-plan.md). Nothing is
downloaded before it is approved.
