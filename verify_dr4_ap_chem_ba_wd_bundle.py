#!/usr/bin/env python3
"""Standalone zero-dependency verifier for AS-024 (16 checks, Python stdlib only)."""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"

CHECKS: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str) -> None:
    CHECKS.append((name, bool(ok), detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_csv(name: str) -> list[dict]:
    with open(DATA / name, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> int:
    manifest = json.loads((ROOT / "SHA256_MANIFEST.json").read_text(encoding="utf-8"))
    bad = [rel for rel, exp in manifest["files"].items() if not (ROOT / rel).exists() or sha256(ROOT / rel) != exp]
    check("C01_manifest_sha256", len(bad) == 0 and len(manifest["files"]) >= 8, f"{len(manifest['files'])} files, {len(bad)} mismatches")

    f1 = FIGS / "fig1_as024_ap_chem_malmquist_and_nullraw_audit.png"
    f2 = FIGS / "fig2_as024_debiased_ba_wd_orbits_and_masses.png"
    check("C02_figures_png", f1.exists() and f2.exists() and f1.stat().st_size > 100000 and f2.stat().st_size > 100000,
          f"fig1={f1.stat().st_size} B, fig2={f2.stat().st_size} B")

    summ = json.loads((DATA / "as024_summary.json").read_text(encoding="utf-8"))
    check("C03_summary_schema", summ["study_id"] == "AS-024" and "null_raw_architecture" in summ, f"study_id={summ['study_id']}")

    e9 = load_csv("dr4_ap_chem_9element_null_raw_audit.csv")
    tot_null = sum(int(r["n_null_raw_in_calib"]) for r in e9)
    ce_row = next(r for r in e9 if r["element"] == "Ce")
    zr_row = next(r for r in e9 if r["element"] == "Zr")
    check("C04_11p15m_null_raw_architecture",
          len(e9) == 9 and tot_null > 11100000 and float(ce_row["pct_null_raw"]) > 82.0 and float(zr_row["pct_null_raw"]) > 91.0,
          f"9 elements total null-raw={tot_null:,}, Ce={ce_row['pct_null_raw']}%, Zr={zr_row['pct_null_raw']}%")

    check("C05_flags38_39_bijection",
          summ["null_raw_architecture"]["flags38_39_bijection_n_checked"] == 42671 and summ["null_raw_architecture"]["flags38_39_null_match_pct"] == 100.0,
          "100.0% exact bijection across 42,671 stars")

    dr = load_csv("dr4_ap_chem_3element_malmquist_drift.csv")
    ce_b = next(r for r in dr if r["element"] == "Ce" and float(r["g_min"]) == 5.0)
    ce_f = next(r for r in dr if r["element"] == "Ce" and float(r["g_min"]) == 12.5)
    drift = float(ce_f["med_calib_dex"]) - float(ce_b["med_calib_dex"])
    infl = float(ce_f["pct_ge_0p50"]) / float(ce_b["pct_ge_0p50"])
    check("C06_ce_malmquist_52x_inflation",
          abs(drift - 0.643) < 0.01 and infl > 50.0,
          f"Ce drift=+{drift:.3f} dex ({ce_b['med_calib_dex']} -> {ce_f['med_calib_dex']}), inflation={infl:.1f}x ({ce_b['pct_ge_0p50']}% -> {ce_f['pct_ge_0p50']}%)")

    nd_f = next(r for r in dr if r["element"] == "Nd" and float(r["g_min"]) == 12.5)
    zr_b = next(r for r in dr if r["element"] == "Zr" and float(r["g_min"]) == 5.0)
    zr_f = next(r for r in dr if r["element"] == "Zr" and float(r["g_min"]) == 11.5)
    check("C07_zr_nd_drift_contrast",
          float(nd_f["pct_ge_0p50"]) < 1.5 and (float(zr_f["med_calib_dex"]) - float(zr_b["med_calib_dex"])) > 0.35,
          f"Nd faint >=+0.50={nd_f['pct_ge_0p50']}% (cleanest), Zr drift=+{float(zr_f['med_calib_dex'])-float(zr_b['med_calib_dex']):.3f} dex")

    tzo = summ["phantom_zr_tzo_audit"]
    check("C08_phantom_zr_tzo_audit",
          tzo["n_extreme_zr_ge_0p85_enriched"] == 3666 and tzo["pct_non_cool_supergiant"] > 99.9 and tzo["n_high_confidence_tzo_plx_ge_10"] == 0,
          f"{tzo['n_hot_or_non_supergiant']}/{tzo['n_extreme_zr_ge_0p85_enriched']} ({tzo['pct_non_cool_supergiant']}%) hot/non-supergiant, 0 high-plx TZOs")

    st = load_csv("as024_debiased_ba_vs_ctrl_stats.csv")
    raw_r = next(r for r in st if r["regime"] == "Raw_all_G_Ce_ge_0.50")
    deb_r = next(r for r in st if r["regime"] == "Debiased_G_le_11.5_dCe_ge_0.65")
    str_r = next(r for r in st if r["regime"] == "Debiased_G_le_11.5_dCe_ge_0.80")
    str10 = next(r for r in st if r["regime"] == "Debiased_G_le_10.5_dCe_ge_0.80")
    check("C09_raw_washed_out_vs_debiased_p_drop",
          float(raw_r["ecc_drop_mw_p"]) > 0.50 and float(deb_r["period_drop_mw_p"]) < 1e-3 and float(deb_r["ecc_drop_mw_p"]) < 0.05,
          f"raw e p={raw_r['ecc_drop_mw_p']} -> debiased P={deb_r['ba_med_period_d']} vs {deb_r['ctrl_med_period_d']} d (p={deb_r['period_drop_mw_p']}), e={deb_r['ba_med_ecc']} vs {deb_r['ctrl_med_ecc']} (p={deb_r['ecc_drop_mw_p']})")

    check("C10_strong_ba_wd_mass_peak_and_dark_frac",
          float(str_r["ba_pct_wd_box_045_085"]) >= 54.0 and float(str10["ba_pct_dark_fr_le_005"]) == 100.0,
          f"G<=11.5 strong Ba WD box={str_r['ba_pct_wd_box_045_085']}%, G<=10.5 strong Ba dark fr<=0.05={str10['ba_pct_dark_fr_le_005']}%")

    cat88 = load_csv("as024_88_bright_debiased_ba_wd_catalog.csv")
    fuv4 = [r for r in cat88 if r["galex_fuv"] != "" and r["galex_sat_risk"] == "False"]
    check("C11_88_bright_catalog_and_4_galex_fuv", len(cat88) == 88 and len(fuv4) == 4, f"catalog={len(cat88)}, unsaturated GALEX FUV={len(fuv4)}")

    sc16 = load_csv("as024_16_showcase_ba_wd_systems.csv")
    sids = {int(r["source_id"]) for r in sc16}
    protos = {1812812550689358336, 1170223252078552448, 4473730638088911360, 4417414069125931648}
    check("C12_blind_prototype_recoveries", len(sc16) == 16 and protos.issubset(sids),
          "Blindly recovered HD 198269, HIP 74491, CSS 998, and Lee 114")

    hr822 = next(r for r in sc16 if int(r["source_id"]) == 4753383522169512448)
    check("C13_naked_eye_hr822_fuv_wd",
          float(hr822["phot_g_mean_mag"]) < 6.6 and 0.44 <= float(hr822["m2"]) <= 0.50 and float(hr822["galex_fuv"]) < 19.0,
          f"HR 822 / HD 17325 G={hr822['phot_g_mean_mag']}, M2={hr822['m2']} M_sun, FUV={hr822['galex_fuv']}")

    circ_new = [r for r in sc16 if int(r["source_id"]) in (4908565500937173120, 5209442837790409600, 4424091952997883392)]
    check("C14_dead_circular_new_wd_discoveries",
          len(circ_new) == 3 and all(float(r["eccentricity"]) < 0.035 for r in circ_new),
          "DR4 4908565500937173120 (e=0.013), AG+02 1859 (e=0.019), DR4 5209442837790409600 (e=0.031)")

    bd28 = next(r for r in sc16 if int(r["source_id"]) == 740983224083875072)
    check("C15_ultramassive_wd_bd28_1872",
          float(bd28["m2"]) >= 1.20 and float(bd28["fluxratio"]) <= 0.02,
          f"BD+28 1872 M2={bd28['m2']} M_sun, fr={bd28['fluxratio']}, P={bd28['period']} d")

    forbidden = ["AstroCore", "AstroGuard", "GPUceratops", "H:\\Projects", "/mnt/h/", "—"]
    rtxt = (ROOT / "README.md").read_text(encoding="utf-8")
    stxt = (DATA / "as024_summary.json").read_text(encoding="utf-8")
    hits = [t for t in forbidden if t in rtxt or t in stxt]
    check("C16_public_hygiene", len(hits) == 0, f"forbidden token hits={hits}")

    n_pass = sum(1 for _, ok, _ in CHECKS if ok)
    print(f"\nSUMMARY: {n_pass}/{len(CHECKS)} CHECKS PASSED")
    return 0 if n_pass == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
