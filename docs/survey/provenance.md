# Provenance metadata (`provenance`)

_Surveyed 2026-12-03 and 2026-12-04. Links opened and licenses read on those dates; commits are the
default-branch HEAD when checked._

**Role in MPAID.** The provenance pass reads what a file says about itself: C2PA manifests (signed),
IPTC/XMP digital source type and AI fields, EXIF and PNG text written by generators and UIs, vendor
signatures (NovelAI) and China's mandatory AIGC implicit label. It needs no weights, runs on the CPU
in milliseconds, and only has something to read on the with-metadata track (pixels-only tracks strip
metadata, so it abstains there). A positive backed by a valid signature from a trusted certificate
is near-proof; unsigned tags are spoofable medium evidence; a negative proves nothing.

**Bottom line.**

- **Try first: C2PA through `c2pa-python`** (MIT OR Apache-2.0, wheels for macOS arm64), run
  offline: turn off remote manifest fetch (it defaults to on) and OCSP, pin the official C2PA Trust
  List and TSA Trust List from `c2pa-org/conformance-public` at a commit, and keep the frozen Interim
  Trust List as a separate, weaker tier. Signers verified for this survey include OpenAI, Microsoft
  (Azure OpenAI), Google (Nano Banana Pro, Pixel Studio), Adobe Firefly, Amazon (Titan/Nova via
  Bedrock), Stability (API), Runway, Luma, Mistral, Getty/iStock AI and TikTok.
- **Try: one unsigned-metadata parser** built on Pillow + defusedxml: IPTC `DigitalSourceType` and
  the 2025.1 AI fields, A1111/Forge/SD.Next/Fooocus `parameters`, ComfyUI `prompt`/`workflow`,
  InvokeAI keys, FLUX reference EXIF, the NovelAI metadata (with an Ed25519 signature that can be
  checked offline) and the GB 45438-2025 `AIGC` label.
- **Camera and phone signatures** (Leica, Sony, Nikon, Fujifilm/Canon roots, Pixel Camera, Samsung
  AI edits) are positive evidence of capture, not of "real". Decided on 2026-12-04: report them,
  but never let them lower P(AI). Their absence must never decide "real".
- **Avoid GPL metadata tooling** (pyexiv2, exiv2 bindings) and do not bundle ExifTool. Everything
  needed is available under MIT/BSD/Apache/PSF terms.
- `wiltodelta/remove-ai-watermarks` (Apache-2.0) has the most complete open "identify" module and is
  a useful checklist of signals, but the repository also contains watermark-removal code. Decided on
  2026-12-04: its identification code paths may be copied with attribution, never its removal code
  (`CLAUDE.md` rule 6).
- Known limits: most platforms and every screenshot strip metadata; unsigned fields are trivially
  forged; even a valid signature proves only who signed, and revocation (Nikon 2025) is visible only
  online.

## Summary

| Candidate | Venue | Code | Weights | License (code / weights) | 24 GB mps | Verdict (G/D/E) |
|---|---|---|---|---|---|---|
| C2PA validation via c2pa-python / c2pa-rs | C2PA specification 2.5 | yes (PyPI wheels) | none | MIT OR Apache-2.0 / n.a. | CPU, ms | try (3/5/2) |
| IPTC DigitalSourceType + 2025.1 AI fields | IPTC NewsCodes; Photo Metadata 2025.1 | own parser | none | vocabulary CC-BY-4.0 / n.a. | CPU, ms | try (2/5/1) |
| Generator/UI parameter tags (A1111, Forge, SD.Next, Fooocus, ComfyUI, InvokeAI, FLUX ref.) | none (conventions) | own parser | none | conventions only (source repos AGPL/GPL/Apache, read only) | CPU, ms | try (2/5/1) |
| NovelAI signed metadata | none (vendor repo) | yes | none | MIT / n.a. | CPU, ms | try (1/5/1) |
| China AIGC implicit label (GB 45438-2025) | national standard | own parser | none | n.a. | CPU, ms | try (3/5/2) |
| remove-ai-watermarks `identify` | none | yes | none | Apache-2.0 (repo also contains removal code) | CPU | maybe, identification path only (3/2/3) |

## Candidates

### C2PA manifests via c2pa-python / c2pa-rs (C2PA specification 2.5)

- **Idea.** Read the embedded C2PA manifest store (JUMBF), validate the claim signature, the hard
  binding (content hash) and the RFC 3161 timestamp, check the signing certificate against a trust
  list, then read what the signer claims: the `c2pa.created` action carries a `digitalSourceType`
  (for example `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`), and since
  spec 2.4 an AI disclosure assertion `c2pa.ai-disclosure` (modelType, modelName, modelIdentifier,
  contentProfile.humanOversightLevel, scientificDomain). Ingredients may carry a digitalSourceType
  too (2.4+). C2PA-specific values: `http://c2pa.org/digitalsourcetype/empty` and
  `http://c2pa.org/digitalsourcetype/trainedAlgorithmicData`. Watermark actions:
  `c2pa.watermarked.bound` (with a `c2pa.soft-binding` assertion), `c2pa.watermarked.unbound`;
  `c2pa.watermarked` is deprecated.
- **Spec status.** [2.5](https://spec.c2pa.org/specifications/specifications/2.5/index.html) (October
  2026) is current; the site's PDF download is still labelled 2.3. 2.4 (April 2026) added the AI
  disclosure assertion, crJSON and `c2pa.repository-receipt`, and moved specVersion into
  claim_generator_info; 2.3 dates from December 2025. Validation states (section 13.3): well-formed,
  valid (signature validated, inside validity, not revoked by OCSP) and trusted (valid plus a trusted
  signing credential).
- **Trust lists.** The official C2PA Trust List and TSA Trust List live in
  [conformance-public](https://github.com/c2pa-org/conformance-public) `trust-list/` (JSON in the
  ETSI TS 119 602 "LoTE" format, plus PEM). Claim-signing certificates need the EKU
  `c2pa-kp-claimSigning` (1.3.6.1.4.1.62558.2.1). CAs on the official list: Adobe, Aretiico,
  Castlabs, DigiCert, Encypher, Google, Huawei, Huanyu Trust, Irdeto, NETLOCK, RealReel, SSL.com,
  Samsung, Snowball, Tauth, Trufo, TrustAsia, Verimago, Whole Earth Labs, Xiaomi, vivo. The Interim
  Trust List (ITL; [verify-site](https://github.com/contentauth/verify-site) `static/trust/`: 27
  anchors, 115 allowed end-entity certificates) was frozen on 2026-01-01 and superseded; validators
  may still check it but must report it separately. ITL anchors include Adobe, Canon, Fujifilm,
  Leica, Nikon, Sony, Microsoft, Samsung, Truepic, Bria, Pinterest and vivo; its allowed list
  includes Black Forest Labs, Stability AI, TikTok, Amazon Web Services (15 certificates), Eleven
  Labs, AFP, Sony, Digimarc and IMATAG. Several AI vendors (BFL, Microsoft, TikTok) appear only on
  the ITL.
- **Conformance program.** The Conforming Products List (385 records at the checked commit) and the
  Asset Rubrics v1.0 (2026-08-06), whose "signals" map manifests to labels: fullyGenAIMedia
  (created + trainedAlgorithmicMedia), partlyGenAICreation (compositeWithTrainedAlgorithmicMedia),
  compositionMayContainGenAI, capturedMedia (digitalCapture or computationalCapture),
  screenCaptureMayContainGenAI, mediaUnknownProvenance, perceptibleGenAI and others, with a Python
  evaluator. The informative white paper
  [Use of Content Credentials to Identify Synthetic and Non-Synthetic Content](https://c2pa.org/wp-content/uploads/sites/33/2026/07/Use-of-Content-Credentials-to-Identify-Synthetic-and-Non-Synthetic-Content.pdf)
  (release 1.0, 2026-07-30) gives the same guidance in prose. MPAID can reuse the signal names
  instead of inventing its own.
- **Reported results.** None as a detector. Precision is high by construction for trusted
  signatures; recall equals the share of images that still carry a manifest, which no independent
  benchmark measures (unverified).
- **Unseen generators and degradations.** Works for any generator whose operator signs, whatever the
  model. Any re-encode, crop or screenshot by a tool that does not re-sign drops or invalidates the
  manifest. A manifest whose hard binding fails is weak evidence of an edit, never of "real".
  Durable Content Credentials (watermark soft binding plus an online manifest lookup) are covered in
  the watermark page.
- **Code and weights.** [c2pa-python](https://github.com/contentauth/c2pa-python) at `26ef635`
  (v0.39.1, released 2026-12-02; Python >= 3.10; wheels include macOS arm64) wraps
  [c2pa-rs](https://github.com/contentauth/c2pa-rs) (`49337ca`; native v0.92.4 in that wheel, latest
  release c2pa-c-ffi-v0.92.5 on 2026-12-03). [c2patool](https://github.com/contentauth/c2patool) is a
  separate repository again (`0597073`, v0.29.0, 2026-11-12). Formats include JPEG, PNG, WebP,
  HEIC/HEIF, AVIF, TIFF, DNG, GIF, JXL, SVG, ARW/NEF (read-only), PDF, MP4/MOV. No weights.
- **License.** c2pa-python, c2pa-rs and c2patool: MIT OR Apache-2.0 (dual; GitHub shows only one of
  them, or NOASSERTION for c2pa-rs). Runtime dependencies of c2pa-python: cryptography
  (Apache-2.0 OR BSD-3-Clause), requests (Apache-2.0), toml (MIT), certifi (MPL-2.0: weak,
  file-level copyleft; fine as an unmodified dependency, but record it). conformance-public is
  CC-BY-4.0, so the trust lists can be redistributed with attribution.
- **Compute.** Native Rust, CPU only, milliseconds per image (not measured). Offline settings:
  `Context.from_dict({"verify": {"remote_manifest_fetch": False, "ocsp_fetch": False}})`; trust is
  set with `trust.trust_anchors` (replaces the built-in anchors), `trust.user_anchors`,
  `trust.allowed_list` and `trust.trust_config` (EKUs); `core.allowed_network_hosts` can also be
  restricted. The library picks the format from the file extension first, so MPAID should pass the
  sniffed MIME type. Profile: fast. `needs_network=False`; an optional online variant (remote
  manifests, OCSP, soft-binding lookup) would set `needs_network=True`.
- **Verdict.** try. G/D/E = 3/5/2. The strongest single evidence MPAID can have when a trusted
  manifest says trainedAlgorithmicMedia; zero recall on stripped files; abstain (never "real") when
  no manifest is found.
- **Registry.** papers `c2pa-spec-2026`, `c2pa-synthetic-guidance-2026`; repos
  `gh-contentauth-c2pa-python`, `gh-contentauth-c2pa-rs`, `gh-contentauth-c2patool`,
  `gh-c2pa-org-conformance-public`, `gh-contentauth-verify-site`.

#### Which AI generators sign or label their outputs (as of 2026-12-03)

| Vendor / product | What the file carries | Trust status | Source |
|---|---|---|---|
| OpenAI (ChatGPT, API: DALL-E 3, GPT-Image) | C2PA since 2024; SynthID watermark added from May 2026; public verifier openai.com/verify (preview) | "OpenAI Media Service" in CPL since 2026-01-28 | [OpenAI](https://openai.com/index/advancing-content-provenance) |
| Microsoft Azure OpenAI (DALL-E, GPT-image) | C2PA issued by "Microsoft Corporation", softwareAgent "Azure OpenAI DALL-E" / "Azure OpenAI ImageGen", description "AI Generated Image" | Microsoft roots on ITL only | [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/concepts/content-credentials) |
| Google (Gemini app, Vertex AI, Ads; Nano Banana Pro) | C2PA from 2025-11-20; SynthID on all its gen-AI images; IPTC DigitalSourceType pledged in 2023 | Google CA on official list; Pixel Studio, Google Photos, Flow, NotebookLM in CPL | [Google](https://blog.google/technology/ai/ai-image-verification-gemini-app/), [IPTC](https://iptc.org/news/google-announces-use-of-iptc-metadata-for-generative-ai-images/) |
| Adobe Firefly | Content Credentials attached to all Firefly outputs | Adobe CA on official list; Firefly itself not in CPL (Adobe entries: AEM Assets, Inspect) | [Adobe, 2024-03-26](https://blog.adobe.com/en/publish/2024/03/26/adobe-summit-2024-expanding-access-content-credentials-enterprises-brands-consumers) |
| Meta AI; Muse Image (2026-07-07) | 2024: IPTC metadata, invisible watermark, visible marker. Muse Image: proprietary "Content Seal" watermark checked online at meta.ai/identification; no C2PA found | not in CPL or ITL | [Meta 2024](https://about.fb.com/news/2024/02/labeling-ai-generated-images-on-facebook-instagram-and-threads/), [Muse](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl/) |
| Midjourney | Announced IPTC DigitalSourceType in 2023; current fields unverified; no C2PA found | not in CPL or ITL | [IPTC 2023](https://iptc.org/news/midjourney-and-shutterstock-ai-sign-up-to-use-of-iptc-digital-source-type-for-generated-ai-content/) |
| Black Forest Labs | Reference code writes EXIF (below); FLUX.2 model card: the FLUX.2 Pro API applies signed C2PA | BFL certificate on ITL allowed list; not in CPL | repos `flux`, `flux2` |
| Stability AI | C2PA on Brand Studio, Stable Audio and Developer Platform API outputs | CPL since 2026-08-26; ITL allowed list | CPL |
| Amazon (Titan Image, Nova Canvas via Bedrock) | Invisible watermark (detection online in Bedrock) and C2PA since 2024-09 | Bedrock in CPL since 2026-07-10, Amazon Ads since 2026-10-27; 15 AWS certificates on ITL | [AWS](https://aws.amazon.com/about-aws/whats-new/2024/09/content-credentials-amazon-titan-image-generator), [Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/watermarking.html) |
| ByteDance (Doubao, BytePlus) | BytePlus docs describe the GB 45438 AIGC metadata fields; a PNG `AIGC` text chunk on Doubao images is reported by secondary sources; C2PA unverified | not in CPL | [BytePlus](https://docs.byteplus.com/en/docs/byteplus-vod/metadata_for_ai-generated_content) |
| TikTok | Reads C2PA to auto-label uploads (2024-05) and said it would attach Content Credentials to TikTok content; testing an invisible watermark that only TikTok can read (2025-11) | TikTok certificate on ITL allowed list; not in CPL | [2024](https://newsroom.tiktok.com/partnering-with-our-industry-to-advance-ai-transparency-and-literacy?lang=en), [2025](https://newsroom.tiktok.com/more-ways-to-spot-shape-and-understand-ai-content?lang=en) |
| LinkedIn | Shows a C2PA icon on signed images and videos; no evidence found that it signs | not in CPL | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a6282984) |
| Other CPL generators | Runway (2026-09-15), Luma (2026-10-08), Mistral AI Suite (2026-11-23), Getty/iStock AI-Generated Image (2026-06/07), Cloudflare Images (2026-11-10) | CPL | conformance-public |
| Ideogram, Leonardo, Recraft, Krea, Draw Things | unverified from primary sources (remove-ai-watermarks fixtures suggest C2PA from Ideogram: secondary) | unverified | - |

#### Cameras and phones that sign captures

| Device | Status | Source |
|---|---|---|
| Leica M11-P (announced 2023-10-26; first camera with Content Credentials) | Leica C2PA Root CA on ITL; later models unverified | [Leica](https://leica-camera.com/en-int/press/new-leica-m11-p) |
| Sony a1 (fw 3.00), a1 II (2.00), a9 III (3.00), from 2025-01 | needs a Sony license; SONY C2PA Root CA G2 on ITL; video authenticity added later | [PetaPixel](https://petapixel.com/2025/01/15/sony-seeks-image-authenticity-with-a1-a1-ii-and-a9-iii-firmware-updates) |
| Nikon Z6III (fw 2.00, 2025-08-27) | suspended 2025-09-04 after a signing flaw; all certificates revoked. Offline validation does not see revocation | [PetaPixel](https://petapixel.com/2025/09/05/nikon-suspends-c2pa-functionality-on-the-z6-iii-due-to-authentication-issue) |
| Canon (R1, R5 Mark II), Fujifilm | Canon and FUJIFILM roots on ITL; shipping firmware unverified (Fujifilm announced in 2024-05) | ITL; [PetaPixel](https://petapixel.com/2024/05/15/fujifilm-to-bring-c2pa-content-authenticity-to-x-and-gfx-cameras) |
| Google Pixel Camera | CPL, assurance level 2, since 2025-06-27 (which Pixel models: unverified here) | CPL |
| Samsung Galaxy S25 | C2PA only on AI-edited images (plus a visible label); Samsung CA on official list | [TechCrunch](https://techcrunch.com/2025/01/22/samsung-unpacked-samsungs-galaxy-s25-will-support-content-credentials-to-identify-ai-generated-images) |
| Xiaomi Camera, vivo Camera, Snapdragon 8 Elite Gen 5 | CPL (Snapdragon at assurance level 2) | CPL |

### IPTC Digital Source Type and AI fields (IPTC NewsCodes; IPTC Photo Metadata Standard 2025.1)

- **Idea.** Read XMP `Iptc4xmpExt:DigitalSourceType`, whose value is a URI from the IPTC
  [Digital Source Type](https://cv.iptc.org/newscodes/digitalsourcetype/) vocabulary (release
  2024-10-23): `trainedAlgorithmicMedia` ("Created using Generative AI"),
  `compositeWithTrainedAlgorithmicMedia` ("Edited using Generative AI", for example in- or
  outpainting), `compositeSynthetic`, `composite`, `algorithmicMedia` (not AI),
  `algorithmicallyEnhanced`, `digitalCapture`, `computationalCapture`, `screenCapture`,
  `digitalCreation`, `dataDrivenMedia`; retired: `softwareImage`, `digitalArt`, `minorHumanEdits`.
  The [Photo Metadata Standard 2025.1](https://www.iptc.org/std/photometadata/specification/IPTC-PhotoMetadata)
  (rev 1, 2025-11-26) adds `Iptc4xmpExt:AISystemUsed`, `AISystemVersionUsed`,
  `AIPromptInformation` and `AIPromptWriterName`. The IPTC
  [user guide](https://www.iptc.org/std/photometadata/documentation/userguide/) asks AI images to
  set DigitalSourceType to trainedAlgorithmicMedia (or compositeSynthetic) and leave Creator empty.
- **Reported results.** n.a.
- **Unseen generators and degradations.** Generator-agnostic, but unsigned (anyone can add or strip
  it) and usually stripped by platforms. Written by Meta AI (per Meta, 2024; Muse Image outputs per
  remove-ai-watermarks, secondary) and pledged by Google and Midjourney (2023). `digitalCapture` in
  plain XMP is a claim, not evidence. compositeWithTrainedAlgorithmicMedia (AI-edited) is outside v1
  scope: report it separately.
- **Code and weights.** No third-party code needed: Pillow reads the XMP packet (`Image.getxmp()`
  needs defusedxml), and the vocabulary is published as JSON. No weights.
- **License.** Vocabulary CC-BY-4.0 (attribution). Parser is MPAID code.
- **Compute.** CPU, milliseconds. Profile: fast.
- **Verdict.** try. G/D/E = 2/5/1. Cheap and generator-agnostic; unsigned, so medium weight.
- **Registry.** papers `iptc-digitalsourcetype-2024`, `iptc-photo-metadata-2025`.

### Generator and UI parameter tags (conventions, no venue)

- **Idea.** Local UIs and reference scripts write generation parameters into PNG text chunks or EXIF.
  Verified in each project's code at the listed commit:

  | Tool (code license) | Where | Keys and values |
  |---|---|---|
  | AUTOMATIC1111 WebUI (AGPL-3.0), `82a973c` | PNG text; JPEG/WebP EXIF UserComment (unicode) | `parameters` (prompt, Negative prompt, Steps, Sampler, CFG scale, Seed, Size, Model hash, ...) |
  | Forge (AGPL-3.0), `dfdcbab` | inherited from A1111 (fork; save path not re-read) | same as A1111 |
  | SD.Next (Apache-2.0), `1dcf575` | PNG text; EXIF UserComment | `parameters` |
  | Fooocus (GPL-3.0), `ae05379` | PNG text; JPEG/WebP EXIF UserComment (0x9286), Software, MakerNote | `parameters`, `fooocus_scheme`; Software "Fooocus v..." |
  | ComfyUI (GPL-3.0), `c3439e0` | PNG text | `prompt` (API graph JSON) plus extra_pnginfo keys, normally `workflow`; off with `--disable-metadata` |
  | InvokeAI (Apache-2.0), `98a0b5f` | PNG text | `invokeai_metadata`, `invokeai_workflow`, `invokeai_graph`, `invokeai_resolved_inputs` |
  | FLUX.1 reference CLI (Apache-2.0), `802fb47` | EXIF; saved as JPEG q95 | Make "Black Forest Labs", Model = model name, Software "AI generated;txt2img;flux" (or img2img), optional ImageDescription = prompt |
  | FLUX.2 reference CLI (Apache-2.0), `50fe516` | EXIF | Make "Black Forest Labs", Software "AI generated;flux2" |

  Midjourney, DALL-E/GPT-Image, Firefly, Meta AI, Google, Ideogram, Leonardo and Draw Things rely on
  C2PA and/or IPTC as listed above; any tool-specific EXIF or PNG keys they write are unverified.
- **Reported results.** n.a.
- **Unseen generators and degradations.** Covers local open-weight generation, much of which reaches
  image-sharing sites with chunks intact (prevalence unverified); stripped by social platforms and
  by any re-save in most editors. Trivially forged.
- **Code and weights.** MPAID's own parser; the key names are facts, so no AGPL/GPL code needs to be
  copied (read for reference only).
- **License.** n.a. for the conventions; source repos registered with their licenses.
- **Compute.** CPU, milliseconds. Profile: fast.
- **Verdict.** try. G/D/E = 2/5/1. Strong hint when present; unsigned.
- **Registry.** repos `gh-automatic1111-stable-diffusion-webui`,
  `gh-lllyasviel-stable-diffusion-webui-forge`, `gh-vladmandic-sdnext`, `gh-lllyasviel-fooocus`,
  `gh-comfy-org-comfyui`, `gh-invoke-ai-invokeai`, `gh-black-forest-labs-flux`,
  `gh-black-forest-labs-flux2`.

### NovelAI signed metadata (vendor repository)

- **Idea.** NovelAI images carry PNG text keys Title, Description, Software = "NovelAI", Source and
  Comment (generation JSON); the same metadata is also stored in the alpha channel's least
  significant bits ("stealth_pngcomp"); WebP uses EXIF. The Comment JSON includes `signed_hash`, an
  Ed25519 signature over the RGB bytes plus the comment, verifiable offline with the public key
  published in NovelAI's MIT repository. Any re-encode breaks the signature; the unsigned keys can
  still be read.
- **Reported results.** n.a. (a valid signature is cryptographic evidence).
- **Unseen generators and degradations.** One service (mostly anime-style images); lost on re-encode.
- **Code and weights.** [novelai-image-metadata](https://github.com/NovelAI/novelai-image-metadata)
  at `3428907` (2026-08-20): reading and verification code, public verify key. No weights.
- **License.** MIT. Ed25519 via `cryptography` (already pulled in by c2pa-python) or PyNaCl
  (Apache-2.0).
- **Compute.** CPU, milliseconds. Profile: fast.
- **Verdict.** try. G/D/E = 1/5/1. Narrow but near-free, and one of the few offline signatures.
- **Registry.** repos `gh-novelai-novelai-image-metadata`.

### China AIGC implicit label (GB 45438-2025)

- **Idea.** The [Measures for Labeling AI-Generated Synthetic Content](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)
  (CAC with three other agencies, issued 2025-03-14, effective 2025-09-01) require explicit labels
  and implicit labels in file metadata. The mandatory national standard
  [GB 45438-2025](https://openstd.samr.gov.cn/bzgk/gb/newGbInfo?hcno=F32EA2A561F1886CD8D606513512D547)
  ("Cybersecurity technology - Labeling method for content generated by artificial intelligence",
  SAMR/SAC, issued 2025-02-28, effective 2025-09-01) defines the implicit label: a metadata
  extension field whose name includes "AIGC", holding JSON with `Label` (1 = AI-generated,
  2 = possibly, 3 = suspected), `ContentProducer`, `ProduceID`, `ReservedCode1`,
  `ContentPropagator`, `PropagateID`, `ReservedCode2`; Annex F gives a signature/hash example for
  ReservedCode1. Digital watermarks are permitted but not required.
- **Where it is stored in images.** TC260 practice guides on file-metadata labels were adopted on
  2025-08-28 (official text not retrieved). Community code and remove-ai-watermarks read an XMP
  namespace `http://www.tc260.org.cn/ns/AIGC/1.0/` with a `TC260:AIGC` element holding the JSON;
  secondary sources report a PNG `AIGC` text chunk (Doubao), EXIF ImageDescription (Tencent Cloud)
  and EXIF UserComment (Honor), and SM3withSM2 signatures (TC260-PG-202511A). All partially
  unverified.
- **Reported results.** n.a.
- **Unseen generators and degradations.** Covers Chinese services that pixel detectors may not have
  seen; which services write it, and where, is only partly verified. Unsigned in most cases;
  stripped like any metadata.
- **Code and weights.** MPAID's own parser; secondary references: BytePlus docs, remove-ai-watermarks.
- **License.** n.a. (standards are free to read on the official site).
- **Compute.** CPU, milliseconds. Profile: fast.
- **Verdict.** try. G/D/E = 3/5/2. Probably the widest unsigned AI label in circulation; read all
  known locations, weight as unsigned unless a signature verifies.
- **Registry.** papers `cac-aigc-labeling-measures-2025`, `gb-45438-2025`.

### remove-ai-watermarks `identify` (identification path only)

- **Idea.** `identify.py` builds a provenance report from C2PA (issuer, claim generator,
  digitalSourceType; it ships no trust anchors), IPTC plus the 2025.1 AI fields, PNG/EXIF
  parameters, the TC260 AIGC label (XMP/PNG/EXIF, producer codes, SM2 signatures with a pinned
  MiniMax key), xAI signature and UUID, Samsung markers, Higgsfield job ids, SynthID inference from
  Google/OpenAI C2PA, optional DWT-DCT and TrustMark decoders, a soft-binding registry snapshot and
  visible-mark templates. It reports "unknown", never "clean", which matches MPAID's abstain rule.
  Its provider table (secondary, dated 2026-09 to 2026-11) lists, among others, Runway and Amazon
  Bedrock C2PA, Apple Image Playground (XMP `photoshop:Credit`, no C2PA) and Meta Muse Image (XMP
  IPTC trainedAlgorithmicMedia).
- **Reported results.** n.a.
- **Code and weights.** [remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks)
  at `5a82d48` (release 0.83.1, 2026-12-03), about 6.6k stars. The repository also contains
  watermark-removal code.
- **License.** Apache-2.0.
- **Compute.** CPU.
- **Verdict.** maybe. G/D/E = 3/2/3. Copy only its identification code paths into `third_party/`
  (Apache-2.0, with attribution), never its removal code, and verify each signal against primary
  sources. Until then it is a checklist of signals and field names for the C2PA and metadata
  passes.
- **Registry.** repos `gh-wiltodelta-remove-ai-watermarks`.

## Metadata tooling and licenses

| Tool | Version checked | License | Use in MPAID |
|---|---|---|---|
| Pillow | 13.0.0 (already a dependency) | MIT-CMU | PNG text, EXIF, XMP packet |
| defusedxml | 0.7.1 | PSF-2.0 | safe XMP parsing (needed by `Image.getxmp()`) |
| c2pa-python | 0.39.1 | MIT OR Apache-2.0 | C2PA (also supplies `cryptography`) |
| cryptography | (c2pa-python dependency) | Apache-2.0 OR BSD-3-Clause | Ed25519 (NovelAI) |
| PyNaCl | 1.6.2 | Apache-2.0 | Ed25519 alternative |
| exifread | 3.5.1 | BSD-3-Clause | not needed (Pillow covers EXIF) |
| piexif | 1.1.3 | MIT | not needed; unmaintained since 2019 |
| python-xmp-toolkit | 2.1.0 | BSD-3-style; needs the Exempi C library (BSD) | not needed |
| pyexiv2 | 2.16.1 | GPL-3.0 | avoid (copyleft) |
| exiv2 (Python binding) | 0.19.2 | GPL-3.0-or-later | avoid (copyleft) |
| ExifTool | 13.65 (2026-12-03) | Perl terms (Artistic or GPL) | optional external CLI only, never bundled |
| pillow-heif | 1.9.0 | BSD-3-Clause wrapper; bundled native libraries unverified | not needed for provenance (c2pa-python reads HEIF/AVIF manifests) |

Recommended stack: Pillow + defusedxml + c2pa-python (+ cryptography for Ed25519). All
Apache-2.0-compatible; certifi (MPL-2.0) comes in through c2pa-python and should be recorded.

## EU AI Act Article 50 and the Code of Practice

The Commission published the final
[Code of Practice on marking and labelling of AI-generated content](https://digital-strategy.ec.europa.eu/en/news/commission-publishes-code-practice-marking-and-labelling-ai-generated-content)
on 2026-06-10. Article 50 transparency obligations apply from 2026-08-02 (per law-firm summaries of
the Digital Omnibus, systems already on the market have until 2026-12-02). Signatories commit to at
least two machine-readable layers (signed, timestamped metadata and an imperceptible watermark;
fingerprinting or logging optional), to offer detection as a public specification, downloadable
software or an API with a strong default of being free, and to watermark-detection interoperability
by 2027-02-02 ([Jones Day](https://www.jonesday.com/en/insights/2026/06/european-commission-publishes-final-code-of-practice-on-marking-and-labelling-aigenerated-content),
[DLA Piper](https://www.dlapiper.com/en-us/insights/publications/2026/07/what-the-eus-new-code-of-practice-means)).
For MPAID this means more signed metadata and possibly public watermark decoders in 2027; the
watermark pass should be easy to extend.

## Known limits

- **Stripping.** Screenshots, most social platforms, messaging apps and re-encoding remove metadata;
  LinkedIn and TikTok read C2PA but this does not make it survive downloads.
- **Spoofing.** Every unsigned field (IPTC, EXIF, PNG text, an AIGC label without a verified
  signature) can be added to a real photo or removed from an AI image. Only a valid C2PA signature
  chaining to a trusted certificate (or NovelAI's Ed25519 signature, or a verified SM2 signature) is
  strong evidence, and even then it proves who signed, not what happened: keys can leak or be
  misused (Nikon Z6III, 2025), and revocation is only visible through OCSP, which the offline pass
  does not query.
- **Negatives.** No manifest or tag means "unknown", never "real" (PLAN.md section 3.2).

## Not pursued

- c2patool as a subprocess: same engine as c2pa-python, plus a binary to manage.
- pyexiv2 / exiv2 bindings (GPL-3.0) and bundled ExifTool: license or external binary; not needed.
- Online verifiers (contentcredentials.org/verify, openai.com/verify, meta.ai/identification,
  Google SynthID Detector, Bedrock watermark detection): network; at most optional online plugins.
  SynthID/Gemini must never be automated (rule 7).
- Resolving Durable Content Credentials (soft-binding manifest lookup): needs network; see the
  watermark page.

## Open questions

- **Positive camera provenance.** How should a trusted camera signature with `digitalCapture` and an
  intact hard binding count: report only, or allowed to lower P(AI)? Risks: signing flaws (Nikon),
  re-photographing an AI image with a signing camera, AI edits after capture. Decided on
  2026-12-04: report only.
- **Interim Trust List.** Accept the frozen ITL as a separately labelled, lower-weight tier (most
  camera roots and the Microsoft, BFL and TikTok certificates are only there), or the official list
  only?
- **Revocation offline.** Keep a local deny-list (for example the revoked Nikon certificates) or allow
  an optional online OCSP check (`needs_network=True`)?
- **Trust-list distribution.** Download the pinned conformance-public lists at install time or bundle
  them (CC-BY-4.0 permits both with attribution)?
- **Asset Rubrics.** Adopt the C2PA signal names and evaluator logic as the evidence vocabulary?
  Check the license that covers the evaluator scripts (the repo LICENSE is CC-BY-4.0).
- **SM2/SM3 signatures** in AIGC labels need an extra library (license not checked); or treat all
  AIGC labels as unsigned.
- **Fixtures.** The with-metadata track needs signed samples from each vendor under redistributable
  terms; the c2pa-rs / c2pa-python test files are a starting point (their licenses to be checked).
