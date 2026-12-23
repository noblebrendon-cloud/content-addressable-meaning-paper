# Content-Addressable Meaning for Backlog Requirements

*A controlled experiment in semantic normalization and provenance*

**Brendon R. Coleman · Working paper v1.0 · December 22, 2026**

[Paper DOI 10.5281/zenodo.25548528](https://doi.org/10.5281/zenodo.25548528) · [Read the paper](Content-Addressable-Meaning-Paper-v1.0.pdf) · [Download the reproduction package](https://github.com/noblebrendon-cloud/content-addressable-meaning-paper/releases/download/v1.0/Content-Addressable-Meaning-Paper-v1.0.zip) · [Research page](https://brendonrcoleman.com/research/content-addressable-meaning/) · [BibTeX](CITATION.bib)

## Research question

Can a reviewer recognize a rewrite of a backlog requirement while retaining the exact words of each revision? Consider “must preserve the source report” and “is required to retain the original report.” Whether those refer to the same obligation depends on whether the two report names refer to the same file. The prototype records the source, normalized claim and evidence separately.

Under a fixed grammar, 36,288 generated texts yielded 432 distinct claims. Of 2,592 comparisons that differed in one field, the comparator classified 2,304 as changes and 288 as contradictions. Treating the two report names as distinct would yield 576 groups. The rules determine which wordings belong together.

The generator, parser and expected answers share a vocabulary. The observations were simulated. Human agreement and live model performance remain unmeasured. This working paper has not undergone peer review.

## Reproduce the results offline

The named ZIP includes the exact seven-page PDF, program, fixtures, recorded results, manifests, rights notice and reproduction instructions. Its SHA-256 is `03c121df610b5b7b2a84ec2ba8ecc43da8f09e1ab19f37d163769ee39bfab5e3`. GitHub also generates source archives with different bytes.

Extract the named ZIP into an empty directory. From inside its top-level folder, run the following with CPython 3.12 or 3.13 and the standard library.

```sh
python3 -I -B reproduce.py
```

Alternatively, run the following from this repository’s root. It checks both file digests, compares the two PDF copies and runs the same reproduction in a temporary directory.

```sh
python3 -I -B verify.py
```

A successful run checks 24 listed files, verifies 11 original files, runs 62 tests, replays eight receipts, and reproduces the recorded follow-up including 432 group digests. Both Python versions were tested on one Linux host. Retain a trusted digest separately for later comparison.

## Citation and provenance

Coleman, Brendon R. (2026). *Content-Addressable Meaning for Backlog Requirements: A Controlled Experiment in Semantic Normalization and Provenance* (Working paper, version 1.0). Zenodo. [https://doi.org/10.5281/zenodo.25548528](https://doi.org/10.5281/zenodo.25548528)

Use this version DOI to cite the experiment as released. The [all-versions DOI](https://doi.org/10.5281/zenodo.25548527) points to the latest version of the paper.

The first draft appeared on December 18, 2026. Version 1.0 preserves the experiment, logs and measurements. [DOI 10.5281/zenodo.25315015](https://doi.org/10.5281/zenodo.25315015) identifies the [original software v0.1.0](https://github.com/noblebrendon-cloud/content-addressable-meaning/releases/tag/v0.1.0) only.

Brendon R. Coleman proposed the question and directed the work. ChatGPT assisted with implementation, testing, analysis, drafting and release preparation.

© 2026 Brendon R. Coleman. All rights reserved. See [RIGHTS.txt](RIGHTS.txt).
