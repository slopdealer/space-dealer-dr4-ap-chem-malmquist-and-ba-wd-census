# Gaia DR4 ap_chem audit: calibrated abundances without raw measurements, a faint-star cerium drift, false zirconium-rich F stars, and barium-star binary candidates (AS-024)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Published:** 2026-12-07  
**Paper:** https://slopdealer.com/research/papers/as-024/

> **Literature update (9 December 2026).** Prior designations are credited for 6 catalogued objects. See the [notice at the end of this file](#literature-update-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

> **Note (9 December 2026).** Some objects in this study have existing catalogue entries that the text does not mention. See [Further catalogue entries](#further-catalogue-entries-9-december-2026) below.

> **Standard checks notice (9 December 2026).** Notes are added for 2 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `data/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

## Key Findings

1. **The 11.16-Million Null-Raw Calibrated Abundance Architecture in `gaiadr4.ap_chem`:** Across `9` audited elements (`Mg, Ca, Si, Ti, Nd, Ce, Sm, Zr, Sr`), `11,155,903` published `*_gspspec_calib` rows have `NULL` uncalibrated `*_gspspec` and `*_gspspec_nlines` columns (`38.9%` for `Mg`, `55.1%` for `Ca`, `81.7%` for `Nd`, `82.1%` for `Ce` [`1,209,685/1,474,054`; `95.8%` of `[Ce/Fe]_calib >= +0.50`], `91.1%` for `Zr`, and `96.2%` for `Sr`). Across `42,671` audited Cerium binaries, `cefe_gspspec_nlines IS NULL` exhibits an exact `100.000%` bijection with `flags_gspspec[38:40] == '99'`.
2. **The Faint-Star Cerium Drift (`+0.643 dex`), Mostly From Calibrated-Only Values:** Across `44,748` unbiased all-sky `gaiadr4.ap_chem` stars (`15,000` `Ce`, `15,000` `Zr`, `14,748` `Nd`), median `[Ce/Fe]_calib` shifts monotonically by `+0.643 dex` (`-0.217` at `G < 9.5` to `+0.426` at `G = 12.5-13.5`; `+0.723 dex` in giants), inflating `[Ce/Fe]_calib >= +0.50` by `53.5x` (`0.78%` to `41.76%`) and completely washing out orbital circularization (`MW p = 0.831`) in raw `[Ce/Fe]` cuts. `[Nd/Fe]_calib` is the cleanest heavy s-process indicator (`<= 1.15%` at `>= +0.50` even at `G = 12.5-13.5`).
3. **The `99.97%` Hot-F-Star Phantom Zirconium Trap & Milky Way TZO Null Result:** Among `3,666` clean extreme `[Zr/Fe]_calib >= +0.85` stars in `gaiadr4.ap_chem`, `3,665/3,666` (`99.97%`) are hot `F/subgiant` stars (`median Teff = 6,247 K`, 5th-percentile `dTeff = -1,358 K`). Zero high-parallax (`plx/err >= 10`) runaway Thorne-Zytkow red supergiants survive; the lone cool luminous giant is outer-disk `132.8 d` semi-regular AGB S-star `DR4 531309036730674688` (`NSVS J0008144+712203`, `3,927 K`, `[Zr/Fe] = +0.93`, `[Ce/Fe] = +0.95`, `plx/err = 5.73`).
4. **G-De-Biased Bright Barium/CH White-Dwarf Binaries & Direct GALEX Far-UV Hot WD Detections:** Applying `Delta[Ce/Fe]_G = [Ce/Fe]_calib - med(G)` across `50,585` enriched Gaia DR4 two-body orbits (`24,163` clean giants) partly recovers, at one of four thresholds tried, post-AGB wind-RLOF shortening (`743.7 d` vs `1,013.9 d`, `MW p = 3.31e-4`), eccentricity circularization (`0.229` vs `0.270`, `MW p = 0.0251`), and the `0.45-0.85 M_sun` CO white-dwarf mass peak (`55.0%` at `Delta[Ce/Fe]_G >= +0.80`; `100.0%` dark `fr <= 0.05` at `G <= 10.5`). Vetting all `88` bright (`G <= 10.8`) de-biased binaries blindly recovers famous prototypes (`HD 198269`, `HIP 74491` with `GALEX FUV = 19.48`, `CSS 998`, `Lee 114`, `HD 201657`) and lists bright Ba/CH white-dwarf candidates (63 of 88 rest on cerium values with no raw measurement, the rest on one line) including naked-eye `HR 822 / HD 17325` (`G = 6.46`, `M_2 = 0.470 M_sun`, `GALEX FUV = 18.84`, `M_FUV = +10.45`), dead-circular CO-WD pairs (`DR4 4908565500937173120` `e = 0.013, 0.609 M_sun`; `DR4 5209442837790409600` `e = 0.031, 0.503 M_sun`; `HD 256709` `e = 0.081, 0.619 M_sun`; `DR4 5210580626166619520` `e = 0.109, 0.539 M_sun`), dead-circular halo CEMP-s He-WD binary `AG+02 1859` (`[M/H] = -1.77, e = 0.019, 0.317 M_sun`), post-CE `21.4 d` FUV-WD pair `DR4 3189030745043915776` (`FUV = 20.11`), and ultra-massive `1.21 M_sun` dark-remnant Ba giant `BD+28 1872`.

## Reproduce Verification (Zero External Dependencies)

```bash
python verify_dr4_ap_chem_ba_wd_bundle.py
```

## Literature update (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 6 objects with a specific SIMBAD type or at least five references: **6** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `4753383522169512448` | HR 822 (HD 17325) | HD 17325 | star | 17 | Status unchanged. Named in the original text as HIP 12855. |
| `4908565500937173120` | Ba+WD DR4 173120 | CD-56 195 | spectroscopic binary | 7 | Status unchanged. |
| `5209442837790409600` | Ba+WD DR4 409600 | TYC 9399-1640-1 | spectroscopic binary | 6 | Status unchanged. |
| `4424091952997883392` | AG+02 1859 | AG+02 1859 | spectroscopic binary | 3 | Status unchanged. Named in the original text as AG+02 1859. |
| `5210580626166619520` | Ba+WD DR4 619520 | CD-75 364 | spectroscopic binary | 2 | Status unchanged. |
| `3364388551725698048` | Ba+WD DR4 698048 | TYC 1348-887-1 | spectroscopic binary | 1 | Status unchanged. |

## Further catalogue entries (9 December 2026)

The SIMBAD re-check recorded elsewhere in this file searched within 3 arcseconds of the Gaia 2016 position. That radius misses stars with large proper motions, and that re-check did not include the variable-star catalogues. A further check run on the same day found the additional entries below. The check searched SIMBAD at the year-2000 position of each star and matched positions against AAVSO VSX, the ASAS-SN variable star catalogue, the ZTF catalogue of periodic variables (Chen et al. 2020) and the Multiple Star Catalog (Tokovinin 2018).

Where the text above describes one of these objects as uncatalogued, new, absent from VSX or unclassified, this table supersedes that description. The measurements reported in this study are not changed by this section.

| Gaia DR4 source ID | Name used in this study | Existing entry | Catalogue | Listed type | Separation (arcsec) |
|---|---|---|---|---|---|
| `3189030745043915776` | Post-CE Ba+WD DR4 915776 | ASASSN-V J040821.55-123442.8 | AAVSO VSX | ROT; period 26.682 d | 0.14 |
| `5336254496038515456` | Ba+WD DR4 515456 | ASAS J114042-5934.9 | AAVSO VSX | VAR | 0.90 |
| `5336254496038515456` | Ba+WD DR4 515456 | ASASSN-V J114041.26-593455.7 | ASAS-SN variable stars | ROT: | 0.35 |

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 2 objects of this study are affected: for **2** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `4424091952997883392` | AG+02 1859 | Unchanged: Gold Discovery | The 208 day circular orbit was first published in Gaia DR3 (Gaia Collaboration, Arenou et al. 2023); the chemical and white dwarf interpretation is ours. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (orbit size significance 10.4 against 10.9 needed), so it is a lower-confidence orbit. |
| `5336254496038515456` | Ba+WD DR4 515456 | Unchanged: Under Review (Known Object) | Gaia DR2 flagged this star as a pulsating variable with a period near 31 days, later reclassified as other by Ripepi et al. (2019); the binary interpretation is ours. The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (orbit size significance 23.5 against 25.6 needed), so it is a lower-confidence orbit. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the Zwicky Transient Facility; the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the AAVSO International Variable Star Index (VSX); the GALEX mission; the All-Sky Automated Survey for Supernovae; the Multiple Star Catalog (Tokovinin). Earlier designations and papers for individual objects are credited in the tables and notes above.
