"""Experiments: ways of staking, selecting and modelling, tested on the walk-forward predictions.

    python -m keiba.lab            -> reports/experiments.md, reports/experiments.json

Input is the out-of-sample table of the last full fit (data/work/oos.pkl) and, when
present, the experimental heads from ``python -m keiba.lab_heads``.

Every idea is scored three ways: over the whole test period, on the DISCOVERY years
(up to 2020) and on the CONFIRMATION years (2021 on). Ideas are meant to be picked on the
discovery years only; the confirmation column then says whether they held up. With this
many ideas, some will look good by luck, so a row counts only if it also holds in the
confirmation years.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from . import betting, exotic, features, model, pipeline, strategy, summary

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "data" / "work"
SPLIT = 2021                      # first confirmation year
BUDGET, UNIT = 5000, 100


# ------------------------------------------------------------------ helpers

def score(stake: np.ndarray, ret: np.ndarray, year: np.ndarray) -> dict:
    """Return rate with a 95% interval, overall and for the two halves. One entry per race."""
    stake, ret, year = np.asarray(stake, float), np.asarray(ret, float), np.asarray(year)
    out = {}
    for name, m in (("all", np.ones(len(stake), bool)), ("disc", year < SPLIT), ("conf", year >= SPLIT)):
        s, r = stake[m], ret[m]
        lo, hi = exotic.boot_ci(s, r, 600)
        out[name] = {"roi": float(r.sum() / s.sum()) if s.sum() else np.nan, "lo": lo, "hi": hi,
                     "races": int((s > 0).sum()), "hit": float((r[s > 0] > 0).mean()) if (s > 0).any() else np.nan}
    return out


def by_race(d: pd.DataFrame, w: np.ndarray) -> dict:
    """Score a set of 単勝 bets (rows of ``d``) staked ``w`` each."""
    g = pd.DataFrame({"race_id": d["race_id"].to_numpy(), "s": w, "r": w * d["ret_win"].to_numpy(),
                      "y": d["date"].dt.year.to_numpy()}).groupby("race_id").agg(s=("s", "sum"), r=("r", "sum"),
                                                                              y=("y", "first"))
    return score(g["s"], g["r"], g["y"])


def allocate(w: np.ndarray, budget: int = BUDGET, unit: int = UNIT) -> np.ndarray:
    """Split a budget over tickets in proportion to ``w``, in whole units (largest remainder).
    With more tickets than units, the heaviest get one unit each."""
    n_units = budget // unit
    w = np.asarray(w, float)
    out = np.zeros(len(w))
    if not len(w) or w.sum() <= 0:
        return out
    if len(w) > n_units:
        keep = np.argsort(-w, kind="stable")[:n_units]
        out[keep] = unit
        return out
    raw = w / w.sum() * n_units
    base = np.floor(raw)
    left = int(n_units - base.sum())
    if left:
        base[np.argsort(-(raw - base), kind="stable")[:left]] += 1
    return base * unit


# ------------------------------------------------------------------ 1. staking 単勝

WIN_WEIGHTS = {
    "均等（全部同じ額）": lambda p, o: np.ones_like(p),
    "勝率に比例（当たりやすい馬に厚く）": lambda p, o: p,
    "払戻が同額になるように（オッズの逆数）": lambda p, o: 1.0 / o,
    "期待値の上乗せ分に比例（期待値−1）": lambda p, o: np.clip(p * o - 1.0, 1e-9, None),
    "ケリー基準（(期待値−1)÷(オッズ−1)）": lambda p, o: np.clip((p * o - 1.0) / (o - 1.0), 1e-9, None),
    "オッズに比例（穴馬に厚く）": lambda p, o: o,
}


def exp_win_staking(o: pd.DataFrame) -> list[dict]:
    rows = []
    for thr in (1.00, 1.10):
        d = o[(o["ev"] >= thr) & (o["p_final"] >= 0.01)]
        p, od = d["p_final"].to_numpy(), d["win_odds"].to_numpy(float)
        for name, fn in WIN_WEIGHTS.items():
            rows.append({"set": f"単勝 期待値{thr:.2f}以上", "weight": name, **by_race(d, fn(p, od))})
    return rows


# ------------------------------------------------------------------ 2. budget slips

def race_candidates(tabs: dict) -> dict | None:
    """Every priced 単勝 / 馬連 / ワイド / 三連複 ticket of one race as flat arrays."""
    bt, p, od, ret, keys = [], [], [], [], []
    for b in ("単勝",) + betting.CORE_TYPES:
        t = tabs.get(b)
        if t is None:
            continue
        bt += [b] * len(t["keys"]); keys += list(t["keys"])
        p.append(t["p"]); od.append(t["odds"]); ret.append(t["ret"])
    if not p:
        return None
    p, od, ret = np.concatenate(p), np.concatenate(od), np.concatenate(ret)
    return {"bt": np.array(bt), "keys": keys, "p": p, "odds": od, "ret": ret, "ev": p * od}


def _top(mask: np.ndarray, key: np.ndarray, n: int) -> np.ndarray:
    idx = np.flatnonzero(mask)
    return idx[np.argsort(-key[idx], kind="stable")[:n]]


def _core(c: dict, thr: float = 1.0, types=betting.CORE_TYPES) -> np.ndarray:
    return np.isin(c["bt"], types) & (c["ev"] >= thr) & (c["p"] >= 0.005)


def _win(c: dict, thr: float) -> np.ndarray:
    return (c["bt"] == "単勝") & (c["ev"] >= thr) & (c["p"] >= 0.01)


SELECTIONS = {
    "単勝だけ（期待値1.10以上）": lambda c, top: np.flatnonzero(_win(c, 1.10)),
    "単勝だけ（期待値1.00以上）": lambda c, top: np.flatnonzero(_win(c, 1.00)),
    "当たりやすい順に50点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["p"], 50),
    "当たりやすい順に20点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["p"], 20),
    "当たりやすい順に10点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["p"], 10),
    "当たりやすい順に5点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["p"], 5),
    "期待値の高い順に20点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["ev"], 20),
    "期待値の高い順に10点": lambda c, top: _top(_core(c) | _win(c, betting.WIN_EV), c["ev"], 10),
    "期待値1.20以上を当たりやすい順に20点": lambda c, top: _top(_core(c, 1.2) | _win(c, 1.2), c["p"], 20),
    "馬連だけ（当たりやすい順に20点）": lambda c, top: _top(_core(c, 1.0, ("馬連",)), c["p"], 20),
    "ワイドだけ（当たりやすい順に20点）": lambda c, top: _top(_core(c, 1.0, ("ワイド",)), c["p"], 20),
    "三連複だけ（当たりやすい順に20点）": lambda c, top: _top(_core(c, 1.0, ("三連複",)), c["p"], 20),
    "単勝＋馬連（当たりやすい順に20点）": lambda c, top: _top(_core(c, 1.0, ("馬連",)) | _win(c, betting.WIN_EV), c["p"], 20),
    "ワイド抜き（単勝・馬連・三連複）当たりやすい順に20点": lambda c, top: _top(
        _core(c, 1.0, ("馬連", "三連複")) | _win(c, betting.WIN_EV), c["p"], 20),
    "ワイド抜き 当たりやすい順に10点": lambda c, top: _top(_core(c, 1.0, ("馬連", "三連複")) | _win(c, betting.WIN_EV), c["p"], 10),
    "ワイド抜き 期待値の高い順に20点": lambda c, top: _top(_core(c, 1.0, ("馬連", "三連複")) | _win(c, betting.WIN_EV), c["ev"], 20),
    "ワイド抜き 期待値の高い順に10点": lambda c, top: _top(_core(c, 1.0, ("馬連", "三連複")) | _win(c, betting.WIN_EV), c["ev"], 10),
    "ワイド抜き 期待値の高い順に5点": lambda c, top: _top(_core(c, 1.0, ("馬連", "三連複")) | _win(c, betting.WIN_EV), c["ev"], 5),
    "単勝だけ（期待値1.00以上・5倍未満）": lambda c, top: np.flatnonzero(_win(c, 1.00) & (c["odds"] < 5)),
    "単勝だけ（期待値1.00以上・10倍未満）": lambda c, top: np.flatnonzero(_win(c, 1.00) & (c["odds"] < 10)),
    "期待値0.90以上 ワイド抜き 当たりやすい順に20点": lambda c, top: _top(
        _core(c, 0.9, ("馬連", "三連複")) | _win(c, 0.9), c["p"], 20),
    "期待値0.80以上 ワイド抜き 当たりやすい順に20点": lambda c, top: _top(
        _core(c, 0.8, ("馬連", "三連複")) | _win(c, 0.8), c["p"], 20),
    "期待値を問わず 馬連・三連複 当たりやすい順に20点": lambda c, top: _top(_core(c, 0.0, ("馬連", "三連複")), c["p"], 20),
    "期待値を問わず 馬連・三連複 当たりやすい順に10点": lambda c, top: _top(_core(c, 0.0, ("馬連", "三連複")), c["p"], 10),
    "期待値を問わず 馬連 当たりやすい順に5点": lambda c, top: _top(_core(c, 0.0, ("馬連",)), c["p"], 5),
    "期待値を問わず 単勝・馬連・三連複 当たりやすい順に10点": lambda c, top: _top(
        _core(c, 0.0, ("馬連", "三連複")) | _win(c, 0.0), c["p"], 10),
    "モデル1位の馬を含む買い目だけ（20点）": lambda c, top: _top(
        (_core(c) | _win(c, betting.WIN_EV)) & np.array([top in k for k in c["keys"]]), c["p"], 20),
    "モデル1位の馬を含まない買い目だけ（20点）": lambda c, top: _top(
        (_core(c) | _win(c, betting.WIN_EV)) & ~np.array([top in k for k in c["keys"]]), c["p"], 20),
}
SLIP_WEIGHTS = {
    "均等": lambda p, o: np.ones_like(p),
    "的中確率に比例": lambda p, o: p,
    "払戻が同額": lambda p, o: 1.0 / o,
    "ケリー基準": lambda p, o: np.clip((p * o - 1.0) / (o - 1.0), 1e-9, None),
    "期待値の上乗せ分": lambda p, o: np.clip(p * o - 1.0, 1e-9, None),
}


def exp_slips(ex: dict, tops: dict) -> list[dict]:
    """5,000 yen per race: which tickets, and how the money is split between them."""
    cands = {rid: (race_candidates(t), t["date"].year) for rid, t in ex.items()}
    rows = []
    for sname, sel in SELECTIONS.items():
        picked = {rid: sel(c, tops.get(rid, -1)) for rid, (c, _) in cands.items() if c is not None}
        for wname, wf in SLIP_WEIGHTS.items():
            st, rt, yr = [], [], []
            for rid, idx in picked.items():
                if not len(idx):
                    continue
                c, y = cands[rid]
                stake = allocate(wf(c["p"][idx], c["odds"][idx]))
                st.append(stake.sum() / 100.0); rt.append(float((stake * c["ret"][idx]).sum()) / 100.0); yr.append(y)
            if st:
                rows.append({"set": sname, "weight": wname, **score(st, rt, yr)})
    return rows


# ------------------------------------------------------------------ 3. which 単勝 bets

def exp_win_slices(o: pd.DataFrame) -> list[dict]:
    d = o[(o["ev"] >= 1.0) & (o["p_final"] >= 0.01)].copy()
    n = d.groupby("race_id")["race_id"].transform("size")
    field = o.groupby("race_id")["race_id"].transform("size").reindex(d.index)
    rank = o.groupby("race_id")["p_final"].rank(ascending=False, method="first").reindex(d.index)
    ev_f = d["p_fund"] * d["win_odds"]
    cls = np.select([d["grade"].isin(["G1", "G2", "G3"]), d["class"].isin(["OP", "3勝"]),
                     d["class"].isin(["1勝", "2勝"])], ["重賞", "3勝・オープン", "1勝・2勝"], "新馬・未勝利")
    slices = {
        "オッズ": pd.cut(d["win_odds"], [0, 5, 10, 20, 50, 1e9], labels=["5倍未満", "5〜10倍", "10〜20倍", "20〜50倍", "50倍以上"]),
        "人気": pd.cut(d["popularity"], [0, 1, 3, 6, 9, 99], labels=["1番人気", "2〜3番人気", "4〜6番人気", "7〜9番人気", "10番人気以下"]),
        "モデルの順位": pd.cut(rank, [0, 1, 3, 6, 99], labels=["1位", "2〜3位", "4〜6位", "7位以下"]),
        "頭数": pd.cut(field, [0, 10, 14, 99], labels=["10頭以下", "11〜14頭", "15頭以上"]),
        "コース": d["surface"].map({"芝": "芝", "ダ": "ダート"}),
        "クラス": pd.Series(cls, index=d.index),
        "馬場": d["going"].map({"良": "良", "稍重": "稍重", "重": "重・不良", "不良": "重・不良"}),
        "オッズ抜きのモデルでも期待値1.0以上": pd.Series(np.where(ev_f >= 1.0, "はい", "いいえ"), index=d.index),
        "オッズとのズレ補正の向き": pd.Series(np.where(d["s_res"] > 0, "上方修正", "下方修正"), index=d.index),
        "同じレースの該当馬の数": pd.cut(n, [0, 1, 2, 99], labels=["1頭", "2頭", "3頭以上"]),
        "期待値": pd.cut(d["ev"], [0.999, 1.05, 1.10, 1.20, 99], labels=["1.00〜1.05", "1.05〜1.10", "1.10〜1.20", "1.20以上"]),
    }
    rows = []
    for dim, s in slices.items():
        for val in [v for v in pd.unique(s.dropna())]:
            m = (s == val).to_numpy()
            if m.sum() < 300:
                continue
            rows.append({"dim": dim, "value": str(val), "bets": int(m.sum()), **by_race(d[m], np.ones(m.sum()))})
    return rows


def noisy_roi(d: pd.DataFrame, thr: float, cap: float, kelly: bool, sigma: float = 0.10, n_sim: int = 20) -> float:
    """Return rate when the odds seen at purchase are the final odds times exp(sigma * z):
    the bet and its size are decided on the seen odds, the payout is at the final odds."""
    rng = np.random.default_rng(0)
    p, od, ret = d["p_final"].to_numpy(), d["win_odds"].to_numpy(float), d["ret_win"].to_numpy()
    st = rt = 0.0
    for _ in range(n_sim):
        seen = od * np.exp(sigma * rng.standard_normal(len(d)))
        sel = (p * seen >= thr) & (seen < cap) & (p >= 0.01)
        w = np.clip((p * seen - 1.0) / (seen - 1.0), 1e-9, None)[sel] if kelly else np.ones(sel.sum())
        st += w.sum(); rt += (w * ret[sel]).sum()
    return float(rt / st) if st else np.nan


def exp_win_grid(o: pd.DataFrame) -> list[dict]:
    """単勝 by expected-value threshold, odds cap and staking, with the odds-movement stress test."""
    rows = []
    for cap in (3.0, 5.0, 10.0, 20.0, 1e9):
        for thr in (1.00, 1.05, 1.10):
            d = o[(o["ev"] >= thr) & (o["win_odds"] < cap) & (o["p_final"] >= 0.01)]
            if len(d) < 300:
                continue
            p, od = d["p_final"].to_numpy(), d["win_odds"].to_numpy(float)
            for wname, kelly in (("均等", False), ("ケリー基準", True)):
                w = np.clip((p * od - 1.0) / (od - 1.0), 1e-9, None) if kelly else np.ones(len(d))
                yrs = d.assign(w=w, r=w * d["ret_win"]).groupby(d["date"].dt.year).agg(s=("w", "sum"), r=("r", "sum"))
                rows.append({"cap": None if cap > 1e8 else cap, "thr": thr, "weight": wname, "bets": len(d),
                             "noise10": noisy_roi(o, thr, cap, kelly, 0.10), "noise20": noisy_roi(o, thr, cap, kelly, 0.20),
                             "years_above": int(((yrs["r"] / yrs["s"]) > 1).sum()), "years": len(yrs),
                             **by_race(d, w)})
    return rows


KELLY_FULL = 0.05     # Kelly fraction at which a horse gets the whole race budget


def kelly(p: np.ndarray, o: np.ndarray) -> np.ndarray:
    return np.clip((p * o - 1.0) / np.clip(o - 1.0, 1e-9, None), 0.0, None)


WIN_RULES = {
    "期待値1.10以上": lambda p, o: p * o >= 1.10,
    "期待値1.00以上": lambda p, o: p * o >= 1.00,
    "期待値1.00以上で5倍未満": lambda p, o: (p * o >= 1.00) & (o < 5),
    "期待値1.10以上、または 期待値1.00以上で5倍未満": lambda p, o: (p * o >= 1.10) | ((p * o >= 1.00) & (o < 5)),
    "期待値1.10以上、または 期待値1.05以上で5倍未満": lambda p, o: (p * o >= 1.10) | ((p * o >= 1.05) & (o < 5)),
    "期待値1.10以上、または 期待値1.05以上で10倍未満": lambda p, o: (p * o >= 1.10) | ((p * o >= 1.05) & (o < 10)),
}
RULE_WEIGHTS = {
    "均等": lambda p, o: np.ones_like(p),
    "ケリー基準に比例": lambda p, o: np.clip(kelly(p, o), 1e-9, None),
    "ケリー基準（上限つき）": lambda p, o: np.clip(np.minimum(1.0, kelly(p, o) / KELLY_FULL), 0.02, None),
}


def exp_win_rules(o: pd.DataFrame, sigmas=(0.10, 0.20), n_sim: int = 20) -> list[dict]:
    """Candidate 単勝 rules for the published slip, with the odds-movement stress test.

    "ケリー基準（上限つき）" is a stake a person can follow: the race budget times
    min(1, Kelly fraction / KELLY_FULL), at least one unit."""
    d0 = o[o["p_final"] >= 0.01]
    p, od, ret = d0["p_final"].to_numpy(), d0["win_odds"].to_numpy(float), d0["ret_win"].to_numpy()
    rows = []
    for rname, rule in WIN_RULES.items():
        sel = rule(p, od)
        d = d0[sel]
        for wname, wf in RULE_WEIGHTS.items():
            w = wf(p[sel], od[sel])
            yrs = d.assign(w=w, r=w * d["ret_win"]).groupby(d["date"].dt.year).agg(s=("w", "sum"), r=("r", "sum"))
            row = {"rule": rname, "weight": wname, "bets": int(sel.sum()), "races": int(d["race_id"].nunique()),
                   "years_above": int(((yrs["r"] / yrs["s"]) > 1).sum()), "years": len(yrs), **by_race(d, w)}
            rng = np.random.default_rng(0)
            for sg in sigmas:
                st = rt = 0.0
                for _ in range(n_sim):
                    seen = od * np.exp(sg * rng.standard_normal(len(od)))
                    m = rule(p, seen)
                    ww = wf(p[m], seen[m])
                    st += ww.sum(); rt += (ww * ret[m]).sum()
                row[f"noise{int(sg * 100)}"] = float(rt / st) if st else np.nan
            rows.append(row)
    return rows


def exp_combined_rule(o: pd.DataFrame, slices: list[dict], k: int = 3) -> dict:
    """Take the best slice values of the discovery years and bet their union/intersection later."""
    ok = [r for r in slices if r["disc"]["races"] >= 500 and r["dim"] != "期待値"]
    best = sorted(ok, key=lambda r: -r["disc"]["roi"])[:k]
    return {"picked_on_discovery": [{"dim": r["dim"], "value": r["value"], "disc": r["disc"]["roi"],
                                     "conf": r["conf"]["roi"], "conf_lo": r["conf"]["lo"], "conf_hi": r["conf"]["hi"],
                                     "conf_races": r["conf"]["races"]} for r in best]}


# ------------------------------------------------------------------ 4. stage-2 variants

def walk_stage2(o: pd.DataFrame, cols: list[str]) -> np.ndarray:
    """Out-of-sample win probabilities from a conditional logit on ``cols`` (year by year)."""
    p = np.full(len(o), np.nan)
    years = sorted(o["year"].unique())
    for y in years[1:]:
        tr, te = o[o["year"] < y], (o["year"] == y).to_numpy()
        p[te] = model.Stage2(cols).fit(tr).predict(o[te])
    return p


def exp_stage2(o: pd.DataFrame, heads: bool) -> list[dict]:
    o = o.copy()
    o["m2"] = o["m"] ** 2
    o["m_field"] = o["m"] * np.log(o.groupby("race_id")["race_id"].transform("size"))
    variants = {
        "現行（勝ち・3着内・オッズ・ズレ補正）": pipeline.FULL_COLS,
        "オッズだけ（人気と不人気の偏りだけ補正）": ["m"],
        "オッズ＋ズレ補正だけ": ["m", "s_res"],
        "ズレ補正なし": ["s_win", "s_top3", "m"],
        "現行＋オッズの2乗": pipeline.FULL_COLS + ["m2"],
        "現行＋オッズ×頭数": pipeline.FULL_COLS + ["m_field"],
    }
    if heads:
        variants.update({
            "現行＋順位学習": pipeline.FULL_COLS + ["s_rank"],
            "勝ちモデルを直近重視に置き換え": ["s_winw", "s_top3", "m", "s_res"],
            "ズレ補正を直近重視に置き換え": ["s_win", "s_top3", "m", "s_resw"],
            "現行＋直近重視のズレ補正": pipeline.FULL_COLS + ["s_resw"],
            "現行＋3着内のズレ補正": pipeline.FULL_COLS + ["s_res3"],
            "全部入り": pipeline.FULL_COLS + ["s_rank", "s_winw", "s_resw", "s_res3"],
        })
    rows = []
    for name, cols in variants.items():
        p = walk_stage2(o, cols)
        ok = np.isfinite(p)
        d = o[ok].assign(p_v=p[ok])
        d["ev_v"] = d["p_v"] * d["win_odds"]
        r = {"variant": name, "cols": cols, "logloss": model.race_logloss(d, d["p_v"].to_numpy())}
        for thr in (1.00, 1.10):
            s = d[(d["ev_v"] >= thr) & (d["p_v"] >= 0.01)]
            r[f"ev{thr:.2f}"] = {"bets": len(s), **by_race(s, np.ones(len(s)))}
        rows.append(r)
    return rows


# ------------------------------------------------------------------ 5. place model for exotics

def exp_place_model(o: pd.DataFrame, tables: dict, pay: dict, lam2: float, lam3: float, heads: bool) -> list[dict]:
    """Second and third place from their own conditional logits instead of p ** lambda."""
    o = o.copy()
    o["lp"] = np.log(np.clip(o["p_final"], 1e-9, None))
    variants = {"現行（勝率のべき乗）": None, "着順ごとのモデル（勝率・3着内・オッズ）": ["lp", "s_top3", "m"]}
    if heads:
        variants["着順ごとのモデル＋3着内のズレ補正"] = ["lp", "s_top3", "m", "s_res3"]
    years = sorted(o["year"].unique())
    rows = []
    for name, cols in variants.items():
        d = o[o["race_id"].isin(tables)].copy()
        if cols is None:
            d["a2"], d["a3"] = d["p_final"] ** lam2, d["p_final"] ** lam3
            d = d[d["year"] >= years[1]]
        else:
            d["a2"] = np.nan; d["a3"] = np.nan
            for y in years[1:]:
                tr = o[o["year"] < y]
                t2, t3 = model.fit_place_logit(tr, 2, cols), model.fit_place_logit(tr, 3, cols)
                te = d["year"] == y
                d.loc[te, "a2"] = np.exp(d.loc[te, cols].to_numpy(float) @ t2)
                d.loc[te, "a3"] = np.exp(d.loc[te, cols].to_numpy(float) @ t3)
            d = d.dropna(subset=["a2"])
        ex = exotic.build(d, tables, pay, lam2, lam3, a_col="a2", b_col="a3")
        r = {"variant": name}
        for label, thr in (("期待値1.00以上", 1.0), ("期待値1.15以上", 1.15)):
            st, rt, yr = [], [], []
            for rid, tabs in ex.items():
                n = g = 0.0
                for bt in exotic.CORE:
                    t = tabs.get(bt)
                    if t is None:
                        continue
                    sel = (t["p"] >= 0.005) & (t["p"] * t["odds"] >= thr)
                    n += sel.sum(); g += t["ret"][sel].sum()
                if n:
                    st.append(n); rt.append(g); yr.append(tabs["date"].year)
            r[label] = score(st, rt, yr)
        # how well the ticket probabilities match what happened (higher is better)
        ll, cnt = 0.0, 0
        for rid, tabs in ex.items():
            t = tabs.get("三連複")
            if t is not None and t["ret"].max() > 0:
                ll += float(np.log(np.clip(t["p"][t["ret"] > 0].sum(), 1e-9, None))); cnt += 1
        r["trio_loglik"] = ll / max(cnt, 1)
        rows.append(r)
    return rows


# ------------------------------------------------------------------ 6. odds before the close

def load_snapshots() -> pd.DataFrame:
    """Pre-race 単勝 boards (keiba.oddswatch) joined with the final odds and the result."""
    files = sorted((features.RAW / "odds_snapshots").glob("*.csv.gz"))
    if not files:
        return pd.DataFrame()
    snap = pd.concat([pd.read_csv(p, dtype={"race_id": str}) for p in files], ignore_index=True)
    if "lead" not in snap.columns:
        snap["lead"] = np.nan
    snap["lead"] = snap["lead"].fillna(15.0)
    _, res, _ = features.load_raw()
    fin = res[["race_id", "number", "win_odds", "finish"]].rename(columns={"win_odds": "final"}).copy()
    fin["number"] = pd.to_numeric(fin["number"], errors="coerce")
    d = snap.merge(fin, on=["race_id", "number"], how="inner")
    d = d[(d["odds"] > 0) & (d["final"] > 0)].copy()
    d["lr"] = np.log(d["final"] / d["odds"])          # > 0: the horse drifted out after the snapshot
    d["win"] = (pd.to_numeric(d["finish"], errors="coerce") == 1).astype(float)
    return d


BANDS = [0, 5, 10, 20, 50, 1e9]
BAND_LABELS = ["5倍未満", "5〜10倍", "10〜20倍", "20〜50倍", "50倍以上"]


def exp_odds_drift() -> dict:
    """How far the 単勝 odds still move between N minutes before post and the close."""
    d = load_snapshots()
    if not len(d):
        return {}
    d["band"] = pd.cut(d["odds"], BANDS, labels=BAND_LABELS)
    out = {"races": int(d["race_id"].nunique()), "days": int(d["race_id"].str[:4].nunique() and
                                                           d["fetched_at"].str[:10].nunique()), "by_lead": [], "by_band": []}
    for lead, g in d.groupby("lead"):
        fav = g[g["odds"] < 10]
        w = g[g["win"] == 1]
        short = g[g["lr"] < -0.10]
        out["by_lead"].append({
            "lead": float(lead), "races": int(g["race_id"].nunique()), "runners": len(g),
            "sd": float(g["lr"].std()), "sd_fav": float(fav["lr"].std()), "mean_fav": float(fav["lr"].mean()),
            "winner_shift": float(w["lr"].mean()) if len(w) else np.nan,
            "short_share": float((g["lr"] < -0.10).mean()),
            "short_win": float(short["win"].mean()) if len(short) else np.nan,
            "short_implied": float((0.8 / short["odds"]).mean()) if len(short) else np.nan})
        for band, b in g.groupby("band", observed=True):
            out["by_band"].append({"lead": float(lead), "band": str(band), "runners": len(b),
                                   "mean": float(b["lr"].mean()), "sd": float(b["lr"].std())})
    return out


def exp_ev_replay(art: dict) -> list[dict]:
    """Run the model on the odds as they stood N minutes before post, pick the 単勝 bets it
    would have published, and see what their expected value was at the final odds.

    Only races after the model's training data are used, so this is what a prediction made
    at that moment would really have been. Few races so far: read it as a direction."""
    snap = load_snapshots()
    if not len(snap):
        return []
    df = features.build_features(use_pedigree=bool(art.get("pedigree")), use_horse_runs=bool(art.get("horse_runs")),
                                 log=lambda *a: None)
    df = df[(df["date"] > pd.Timestamp(art["trained_through"])) & df["race_id"].isin(set(snap["race_id"]))]
    if not len(df):
        return []
    boosters = pipeline.boosters(art)
    feats = art["feats"]
    for f_ in feats:
        if f_ not in df.columns:
            df[f_] = np.nan

    def probs(rows: pd.DataFrame, odds_col: str) -> pd.Series:
        r = model.add_market_features(rows, odds_col)
        s = model.predict_stage1(boosters, r, feats)
        r["s_win"], r["s_top3"], r["s_res"] = s["s_win"], s["s_top3"], s["s_res"]
        return pd.Series(model.Stage2(pipeline.FULL_COLS, np.asarray(art["s2_full"])).predict(r), index=rows.index)

    out = []
    for lead, g in snap.groupby("lead"):
        rows = df.merge(g[["race_id", "number", "odds", "final"]], on=["race_id", "number"], how="inner")
        full = rows.groupby("race_id")["odds"].transform("size") == rows.groupby("race_id")["horse_id"].transform("size")
        rows = rows[full & rows["final"].notna()].reset_index(drop=True)
        if not len(rows):
            continue
        rows["p_then"] = probs(rows, "odds")
        rows["p_close"] = probs(rows, "final")
        rows["ev_then"] = rows["p_then"] * rows["odds"]
        rows["ret"] = rows["win"] * rows["final"]
        rows["ev_final"] = rows["p_close"] * rows["final"]
        won = rows[rows["win"] == 1]
        ll = lambda v: float(-np.log(np.clip(v, 1e-6, None)).mean()) if len(won) else np.nan
        fit = {"ll_then": ll(won["p_then"]), "ll_mkt_then": ll(0.8 / won["odds"]),
               "ll_close": ll(won["p_close"]), "ll_mkt_close": ll(0.8 / won["final"])}
        for thr in (1.00, 1.10):
            s = rows[(rows["ev_then"] >= thr) & (rows["p_then"] >= 0.01)]
            c = rows[(rows["ev_final"] >= thr) & (rows["p_close"] >= 0.01)]
            out.append({"lead": float(lead), "thr": thr, "races": int(rows["race_id"].nunique()), "bets": len(s),
                        "close_bets": len(c), "both": int(len(s.index.intersection(c.index))),
                        "move": float(np.log(s["final"] / s["odds"]).mean()) if len(s) else np.nan, **fit,
                        "ev_then": float(s["ev_then"].mean()) if len(s) else np.nan,
                        "ev_same_p": float((s["p_then"] * s["final"]).mean()) if len(s) else np.nan,
                        "ev_close": float((s["p_close"] * s["final"]).mean()) if len(s) else np.nan,
                        "roi": float(s["ret"].mean()) if len(s) else np.nan})
    return out


def exp_late_move(art: dict) -> dict:
    """Can the move of the 単勝 odds between 15 minutes before post and the close be foreseen?

    A straight line fitted on the other race days (leave one day out) predicts log(final / odds
    at 15 min) from: how the odds moved from 30 to 15 minutes, how cheap the model thinks the
    horse is, and how long the odds are. The model is then run again on the foreseen odds."""
    snap = load_snapshots()
    if not len(snap):
        return {}
    w = snap.pivot_table(index=["race_id", "number"], columns=snap["lead"].round().astype(int), values="odds")
    if not {15, 30} <= set(w.columns):
        return {}
    w = w[[15, 30]].rename(columns={15: "o15", 30: "o30"}).dropna().reset_index()
    fin = snap.groupby(["race_id", "number"])[["final", "win"]].first().reset_index()
    df = features.build_features(use_pedigree=bool(art.get("pedigree")), use_horse_runs=bool(art.get("horse_runs")),
                                 log=lambda *a: None)
    df = df[df["date"] > pd.Timestamp(art["trained_through"])]
    d = df.drop(columns=["win"], errors="ignore").merge(w, on=["race_id", "number"]).merge(fin, on=["race_id", "number"])
    full = d.groupby("race_id")["o15"].transform("size") == d["race_id"].map(df.groupby("race_id").size())
    d = d[full].reset_index(drop=True)
    days = d["date"].dt.date
    if days.nunique() < 3:
        return {}
    boosters, feats = pipeline.boosters(art), art["feats"]
    for f_ in feats:
        if f_ not in d.columns:
            d[f_] = np.nan

    def probs(col: str) -> np.ndarray:
        r = model.add_market_features(d, col)
        s_ = model.predict_stage1(boosters, r, feats)
        r["s_win"], r["s_top3"], r["s_res"] = s_["s_win"], s_["s_top3"], s_["s_res"]
        return np.asarray(model.Stage2(pipeline.FULL_COLS, np.asarray(art["s2_full"])).predict(r))

    d["p15"] = probs("o15")
    y = np.log(d["final"] / d["o15"]).values
    x = np.column_stack([np.ones(len(d)), np.log(d["o15"] / d["o30"]), np.log(d["p15"] * d["o15"]), np.log(d["o15"])])
    pred = np.zeros(len(d))
    for day in days.unique():
        te = (days == day).values
        pred[te] = x[te] @ np.linalg.lstsq(x[~te], y[~te], rcond=None)[0]
    q = 1 / (d["o15"] * np.exp(pred))           # keep the board's total as it stood at 15 minutes
    d["ohat"] = 1 / (q * (1 / d["o15"]).groupby(d["race_id"]).transform("sum") / q.groupby(d["race_id"]).transform("sum"))
    d["phat"], d["pclose"] = probs("ohat"), probs("final")
    won = d[d["win"] == 1]
    ll = lambda v: float(-np.log(np.clip(v, 1e-6, None)).mean())
    rm = lambda a, b, m: float(np.sqrt((np.log(a[m] / b[m]) ** 2).mean()))
    short = (d["o15"] < 10).values
    ev_close = d["pclose"] * d["final"]
    rules = []
    for name, m in (("15 分前のオッズで期待値 1.00 以上", (d["p15"] * d["o15"] >= 1) & (d["p15"] >= 0.01)),
                    ("先読みしたオッズで期待値 1.00 以上", (d["phat"] * d["ohat"] >= 1) & (d["phat"] >= 0.01)),
                    ("確定オッズで期待値 1.00 以上（答え）", (ev_close >= 1) & (d["pclose"] >= 0.01))):
        s_ = d[m]
        rules.append({"rule": name, "bets": len(s_), "still": int((ev_close[m] >= 1).sum()),
                      "ev_close": float(ev_close[m].mean()) if len(s_) else np.nan,
                      "roi": float((s_["win"] * s_["final"]).mean()) if len(s_) else np.nan})
    return {"races": int(d["race_id"].nunique()), "days": int(days.nunique()),
            "coef": [float(v) for v in np.linalg.lstsq(x, y, rcond=None)[0]],
            "rmse_now": rm(d["final"], d["o15"], slice(None)), "rmse_hat": rm(d["final"], d["ohat"], slice(None)),
            "rmse_now_short": rm(d["final"], d["o15"], short), "rmse_hat_short": rm(d["final"], d["ohat"], short),
            "ll_now": ll(won["p15"]), "ll_hat": ll(won["phat"]), "ll_close": ll(won["pclose"]), "rules": rules}


# ------------------------------------------------------------------ report

def _pc(v) -> str:
    return "—" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v * 100:.1f}%"


def _cells(s: dict) -> str:
    a, d, c = s["all"], s["disc"], s["conf"]
    if a["races"] < 100:
        return "該当ほぼなし | — | — | — | —"
    return (f"**{_pc(a['roi'])}** | {_pc(a['lo'])}〜{_pc(a['hi'])} | {_pc(d['roi'])} | {_pc(c['roi'])} | "
            f"{_pc(c['lo'])}〜{_pc(c['hi'])}")


HEAD = f"回収率 | 偶然の幅 | 〜{SPLIT - 1}年 | {SPLIT}年〜 | {SPLIT}年〜の幅"


def takeaways(res: dict) -> list[str]:
    """Plain-language conclusions, with the numbers read from the results."""
    out = []
    pick = lambda rows, **kw: next((r for r in rows if all(r.get(k) == v for k, v in kw.items())), None)
    rng = lambda r: f"{_pc(r['all']['roi'])}（偶然の幅 {_pc(r['all']['lo'])}〜{_pc(r['all']['hi'])}、{SPLIT}年〜 {_pc(r['conf']['roi'])}）"
    a = pick(res.get("win_rules", []), rule="期待値1.10以上", weight="均等")
    b = pick(res.get("win_rules", []), rule="期待値1.10以上", weight="ケリー基準（上限つき）")
    if a and b:
        out.append(f"**賭け金に重みをつけると成績が安定する。** 単勝の期待値 1.10 以上を均等に買うと {rng(a)}、"
                   f"自信の度合い（ケリー基準）で金額を変えると {rng(b)}。回収率の差は小さいが、偶然の幅の下限が上がる。"
                   "→ 買い目 A に採用。")
        out.append(f"**ただし、買ったあとのオッズのずれに弱い。** 同じ買い方でも、買った時点のオッズが確定から 1 割ずれると "
                   f"{_pc(b['noise10'])}、2 割ずれると {_pc(b['noise20'])}。どの選び方・配り方でもこの落ち方はほぼ同じで、"
                   "ここが最大の弱点。→ 全レースの発走 15 分前オッズを記録して、実際のずれを測ることにした。")
    c = pick(res.get("win_grid", []), cap=5.0, thr=1.0, weight="均等")
    if c:
        out.append(f"**いちばん堅いのは「人気馬なのに期待値が高い」とき。** 単勝 5 倍未満で期待値 1.00 以上の馬は {rng(c)}、"
                   f"年ごとに見ても {c['years_above']}/{c['years']} 年で 100% 超。該当は年 200 頭ほどと少ない。"
                   "ケリー基準の配り方は、こういう馬に自然と厚く張る。")
    w = pick(res.get("slips", []), set="ワイドだけ（当たりやすい順に20点）", weight="均等")
    n = pick(res.get("slips", []), set="ワイド抜き（単勝・馬連・三連複）当たりやすい順に20点", weight="ケリー基準")
    o50 = pick(res.get("slips", []), set="当たりやすい順に50点", weight="均等")
    if w and n and o50:
        out.append(f"**5,000 円の買い目は、ワイドを外して点数を絞り、ケリー基準で配るのが良かった。** "
                   f"ワイドだけだと {_pc(w['all']['roi'])}、50 点を均等に買うと {_pc(o50['all']['roi'])}、"
                   f"ワイド抜き 20 点をケリー基準で配ると {rng(n)}（当たりがあるレースは {_pc(n['all']['hit'])}）。"
                   "→ 買い目 B に採用。多くの案から選んだ結果なので、実力は 100% 前後と見ておくのが妥当。")
    s2 = res.get("stage2", [])
    if s2:
        full = [r for r in s2 if len(r["cols"]) >= 4]
        lo, hi = min(r["logloss"] for r in full), max(r["logloss"] for r in full)
        out.append(f"**予測モデルを増やしても良くならなかった。** 順位を直接学習するモデル、直近の年を重く見るモデルなどを"
                   f"足したり入れ替えたりしても、予測のずれは {lo:.4f}〜{hi:.4f} とほぼ同じで、回収率の差も偶然の範囲。"
                   "今の特徴量で引き出せる情報はほぼ使い切っていて、血統を加えたときの改善もわずかだった。伸ばすなら別の種類の情報（調教、直前のオッズの動きなど）が必要。")
    pm = res.get("place_model", [])
    if len(pm) >= 2:
        out.append(f"**2 着・3 着の確率を着順ごとのモデルで出すと、わずかに良い。** 馬連・ワイド・三連複（期待値 1.00 以上）が "
                   f"{_pc(pm[0]['期待値1.00以上']['all']['roi'])} → {_pc(pm[1]['期待値1.00以上']['all']['roi'])}。"
                   "差は偶然の範囲だが当てやすさの指標は一貫して改善した。→ 採用（表の 2 行目の方法）。")
    return out


def write_report(res: dict) -> str:
    out = ["# いろいろ試した結果（賭け金の配分・買い目の選び方・モデル）\n",
           "過去の検証用の予測（各年をそれより前のデータだけで学習）を使い、買い方やモデルの案を同じ物差しで比べました。"
           f"案が多いと、どれかは偶然よく見えます。そこで期間を「〜{SPLIT - 1}年」（案を選ぶ期間）と「{SPLIT}年〜」"
           "（確かめる期間）に分け、**両方で良い案だけを信用する**ことにしています。"
           "回収率は確定オッズ・公式の払戻金で計算しています。\n"]
    if res.get("takeaways"):
        out += ["## わかったこと\n"] + [f"- {t}" for t in res["takeaways"]] + [""]
    out += ["## 1. 単勝の賭け金に重みをつける\n",
            "同じ馬を買うとして、賭け金の配り方だけを変えた場合です。\n",
            f"| 買う馬 | 配り方 | {HEAD} |", "|---|---|---|---|---|---|---|"]
    for r in res.get("win_staking", []):
        out.append(f"| {r['set']} | {r['weight']} | {_cells(r)} |")
    out += ["", "## 2. 1レース5,000円の買い目（オープン以上のレース）\n",
            "「どの買い目を選ぶか」と「5,000円をどう配るか」の組み合わせです。配り方は 100 円単位で、"
            "買い目が 1 点もないレースは買いません。「当たり」は払戻が 1 円でもあったレースの割合です。\n",
            f"| 買い目の選び方 | 配り方 | {HEAD} | 当たり | レース数 |", "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(res.get("slips", []), key=lambda r: -r["all"]["roi"]):
        out.append(f"| {r['set']} | {r['weight']} | {_cells(r)} | {_pc(r['all']['hit'])} | {r['all']['races']:,} |")
    out += ["", "## 3. 単勝で期待値1.00以上の馬を、条件で分けると\n",
            f"| 条件 | 区分 | 点数 | {HEAD} |", "|---|---|---|---|---|---|---|---|"]
    for r in res.get("win_slices", []):
        out.append(f"| {r['dim']} | {r['value']} | {r['bets']:,} | {_cells(r)} |")
    cr = res.get("combined_rule", {}).get("picked_on_discovery", [])
    out += ["", f"〜{SPLIT - 1}年で成績が良かった区分の上位と、その後（{SPLIT}年〜）の成績:\n"]
    out += [f"- {r['dim']}＝{r['value']}: 〜{SPLIT - 1}年 {_pc(r['disc'])} → {SPLIT}年〜 {_pc(r['conf'])}"
            f"（幅 {_pc(r['conf_lo'])}〜{_pc(r['conf_hi'])}、{r['conf_races']:,} レース）" for r in cr]
    out += ["", "### 単勝：期待値の基準 × オッズの上限 × 配り方\n",
            "「1割ずれ」「2割ずれ」は、買った時点のオッズが確定オッズからそれだけランダムにずれていた場合の回収率です"
            "（選ぶのも配るのもずれたオッズで行い、払戻は確定オッズ）。「100%超の年」は年ごとに見て 100% を超えた年数です。\n",
            f"| オッズの上限 | 期待値 | 配り方 | 点数 | {HEAD} | 1割ずれ | 2割ずれ | 100%超の年 |",
            "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in res.get("win_grid", []):
        cap = "なし" if r["cap"] is None else f"{r['cap']:.0f}倍未満"
        out.append(f"| {cap} | {r['thr']:.2f}以上 | {r['weight']} | {r['bets']:,} | {_cells(r)} | {_pc(r['noise10'])} | "
                   f"{_pc(r['noise20'])} | {r['years_above']}/{r['years']} |")
    out += ["", "### 単勝：予想レポートに載せる買い方の候補\n",
            "「ケリー基準（上限つき）」は、1 レースの予算に min(1, ケリー基準の割合 ÷ 5%) を掛けた額を買う方法です"
            "（自信が大きい馬ほど多く、最大で予算いっぱい）。\n",
            f"| 選び方 | 配り方 | 点数 | {HEAD} | 1割ずれ | 2割ずれ | 100%超の年 |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in res.get("win_rules", []):
        out.append(f"| {r['rule']} | {r['weight']} | {r['bets']:,} | {_cells(r)} | {_pc(r['noise10'])} | "
                   f"{_pc(r['noise20'])} | {r['years_above']}/{r['years']} |")
    out += ["", "## 4. 予測モデルの組み立てを変える\n",
            "「予測のずれ」は小さいほど良い指標です（勝ち馬につけた確率の対数、レース平均）。\n",
            f"| モデル | 予測のずれ | 期待値1.00以上: {HEAD} | 期待値1.10以上: 回収率 | 偶然の幅 | {SPLIT}年〜 |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for r in res.get("stage2", []):
        b = r["ev1.10"]
        tail = (f"**{_pc(b['all']['roi'])}** | {_pc(b['all']['lo'])}〜{_pc(b['all']['hi'])} | {_pc(b['conf']['roi'])}"
                if b["all"]["races"] >= 100 else "該当ほぼなし | — | —")
        out.append(f"| {r['variant']} | {r['logloss']:.4f} | {_cells(r['ev1.00'])} | {tail} |")
    out += ["", "## 5. 2着・3着の確率の出し方を変える（馬連・ワイド・三連複）\n",
            "「三連複の当てやすさ」は大きい（0 に近い）ほど良い指標です。\n",
            f"| 方法 | 三連複の当てやすさ | 期待値1.00以上: {HEAD} | 期待値1.15以上: 回収率 | {SPLIT}年〜 |",
            "|---|---|---|---|---|---|---|---|---|"]
    for r in res.get("place_model", []):
        b = r["期待値1.15以上"]
        out.append(f"| {r['variant']} | {r['trio_loglik']:.3f} | {_cells(r['期待値1.00以上'])} | "
                   f"**{_pc(b['all']['roi'])}** | {_pc(b['conf']['roi'])} |")
    dr = res.get("odds_drift") or {}
    if dr.get("by_lead"):
        out += ["", "## 6. 発走前のオッズは、締切までにどれだけ動くか\n",
                f"開催日の全レースについて、発走の何分か前の単勝オッズを記録し、確定オッズと比べました（{dr['races']} レース）。"
                "「ずれ」は確定オッズ ÷ その時点のオッズのばらつき（対数の標準偏差）で、0.10 なら 1 割前後動くという意味です。"
                "検証（上の 1〜5）は確定オッズで計算しているので、ここのずれの分だけ実際の成績は検証より悪くなります。\n",
                "| 発走の何分前 | レース数 | 全馬のずれ | 10倍未満の馬のずれ | 10倍未満の平均変化 | 勝ち馬の平均変化 | 1割以上下がった馬の勝率（その時点のオッズが示す勝率） |",
                "|---|---|---|---|---|---|---|"]
        for r in sorted(dr["by_lead"], key=lambda r: -r["lead"]):
            out.append(f"| {r['lead']:g} 分前 | {r['races']} | {r['sd']:.2f} | {r['sd_fav']:.2f} | {(np.exp(r['mean_fav']) - 1) * 100:+.0f}% | "
                       f"{(np.exp(r['winner_shift']) - 1) * 100:+.0f}% | {_pc(r['short_win'])}（{_pc(r['short_implied'])}） |")
        out += ["", "オッズ帯ごとの平均変化（＋は確定までにオッズが上がる）:\n",
                "| 発走の何分前 | " + " | ".join(BAND_LABELS) + " |", "|---|" + "---|" * len(BAND_LABELS)]
        for lead in sorted({r["lead"] for r in dr["by_band"]}, reverse=True):
            cells = []
            for b in BAND_LABELS:
                r = next((x for x in dr["by_band"] if x["lead"] == lead and x["band"] == b), None)
                cells.append("—" if r is None else f"{(np.exp(r['mean']) - 1) * 100:+.0f}%（ずれ {r['sd']:.2f}）")
            out.append(f"| {lead:g} 分前 | " + " | ".join(cells) + " |")
    rp = res.get("ev_replay") or []
    if rp:
        out += ["", "その時点のオッズでモデルを動かし、単勝の買い目を選んだ場合に、確定オッズで見た期待値がどうなったか"
                "（モデルの学習に使っていないレースだけ。レース数が少ないので目安）:\n",
                "| 発走の何分前 | 基準 | レース数 | 点数 | 選んだ時点の期待値 | 確定オッズでの期待値（勝率そのまま） | 確定オッズでの期待値（勝率も計算し直し） | 実際の回収率 |",
                "|---|---|---|---|---|---|---|---|"]
        f2 = lambda v: "—" if v is None or np.isnan(v) else f"{v:.2f}"
        for r in sorted(rp, key=lambda r: (r["thr"], -r["lead"])):
            out.append(f"| {r['lead']:g} 分前 | 期待値{r['thr']:.2f}以上 | {r['races']} | {r['bets']} | {f2(r['ev_then'])} | "
                       f"{f2(r['ev_same_p'])} | {f2(r['ev_close'])} | {_pc(r['roi'])} |")
        if "close_bets" in rp[0]:
            out += ["", "予想を出す時刻を遅らせると、確定オッズで選んだ場合の買い目にどれだけ近づくか（期待値 1.00 以上）。"
                    "「選んだ馬のオッズの変化」がマイナスなら、モデルが買いと見た馬はそのあと売れて配当が下がったという意味:\n",
                    "| 発走の何分前 | 選んだ点数 | 確定オッズなら選ぶ点数 | 両方に入る点数 | 選んだ馬のオッズの変化 |", "|---|---|---|---|---|"]
            for r in sorted((r for r in rp if r["thr"] == 1.00), key=lambda r: -r["lead"]):
                mv = "—" if np.isnan(r["move"]) else f"{(np.exp(r['move']) - 1) * 100:+.0f}%"
                out.append(f"| {r['lead']:g} 分前 | {r['bets']} | {r['close_bets']} | {r['both']} | {mv} |")
            out += ["", "勝ち馬の当てやすさ（小さいほど良い。同じレースでの比較）。その時点のオッズより確定オッズのほうがずっと良く当たるなら、"
                    "締切直前に入るお金が多くの情報を持っているということ:\n",
                    "| 発走の何分前 | その時点のオッズだけ | その時点のオッズ＋モデル | 確定オッズだけ | 確定オッズ＋モデル |", "|---|---|---|---|---|"]
            for r in sorted((r for r in rp if r["thr"] == 1.00), key=lambda r: -r["lead"]):
                out.append(f"| {r['lead']:g} 分前 | {r['ll_mkt_then']:.3f} | {r['ll_then']:.3f} | {r['ll_mkt_close']:.3f} | {r['ll_close']:.3f} |")
    lm = res.get("late_move") or {}
    if lm:
        c = lm["coef"]
        out += ["", f"**締切までのオッズの動きを先読みできるか**（発走 15 分前の時点で、確定オッズを予測する。{lm['races']} レース・{lm['days']} 日、"
                "ほかの日のデータで作った式をその日に当てはめた結果）。使うのは、30 分前から 15 分前までの動き"
                f"（係数 {c[1]:+.2f}: 動いた向きにさらに動く）、モデルが割安と見ている度合い（{c[2]:+.2f}: 割安な馬ほど売れて下がる）、"
                f"オッズの高さ（{c[3]:+.2f}: 人気薄ほど最後に上がる）:\n",
                "| | 15 分前のオッズのまま | 先読みしたオッズ | 確定オッズ |", "|---|---|---|---|",
                f"| 確定オッズとのずれ（全馬） | {lm['rmse_now']:.2f} | {lm['rmse_hat']:.2f} | 0 |",
                f"| 確定オッズとのずれ（10 倍未満の馬） | {lm['rmse_now_short']:.2f} | {lm['rmse_hat_short']:.2f} | 0 |",
                f"| 勝ち馬の当てやすさ（オッズ＋モデル、小さいほど良い） | {lm['ll_now']:.3f} | {lm['ll_hat']:.3f} | {lm['ll_close']:.3f} |",
                "", "| 単勝の選び方 | 点数 | うち確定オッズでも期待値 1.00 以上 | 確定オッズでの期待値 | 実際の回収率 |", "|---|---|---|---|---|"]
        for r in lm["rules"]:
            out.append(f"| {r['rule']} | {r['bets']} | {r['still']} | {r['ev_close']:.2f} | {_pc(r['roi'])} |")
    out.append("")
    text = "\n".join(out)
    (ROOT / "reports" / "experiments.md").write_text(text)
    (ROOT / "reports" / "experiments.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float))
    return text


def load() -> tuple[pd.DataFrame, dict, bool]:
    o = pd.read_pickle(WORK / "oos.pkl")
    art = pipeline.load_artifacts()
    hp = WORK / "lab_heads.pkl"
    heads = hp.exists()
    if heads:
        o = o.merge(pd.read_pickle(hp), on=["race_id", "horse_id"], how="left")
        o = o[o["s_rank"].notna()]
    _, _, payouts = features.load_raw()
    o = summary._win_frame(o, payouts)
    o["year"] = o["date"].dt.year
    return o, {"art": art, "payouts": payouts}, heads


def main(argv: list[str] | None = None) -> int:
    only = set(argv or sys.argv[1:])
    prev = json.loads((ROOT / "reports" / "experiments.json").read_text()) \
        if only and (ROOT / "reports" / "experiments.json").exists() else {}
    res = dict(prev)
    run = lambda k: not only or k in only
    if only == {"drift"}:
        # needs only the stored model and the odds snapshots, not the walk-forward table
        # (data/work/oos.pkl is not committed and is gone on a fresh machine)
        art = pipeline.load_artifacts()
    else:
        o, ctx, heads = load()
        art, payouts = ctx["art"], ctx["payouts"]
        tables = pipeline.odds_tables(features.load_odds())
        pay = strategy.payout_maps(payouts[payouts["race_id"].isin(tables)])
    if run("win"):
        res["win_staking"] = exp_win_staking(o)
        res["win_slices"] = exp_win_slices(o)
        res["combined_rule"] = exp_combined_rule(o, res["win_slices"])
        res["win_grid"] = exp_win_grid(o)
        res["win_rules"] = exp_win_rules(o)
    if run("slips"):
        ex = exotic.build(o, tables, pay, art["lam2"], art["lam3"], **pipeline.place_cols(o))
        top = o.loc[o.groupby("race_id")["p_final"].idxmax()]
        res["slips"] = exp_slips(ex, top.set_index("race_id")["number"].astype(int).to_dict())
    if run("stage2"):
        res["stage2"] = exp_stage2(o, heads)
    if run("place"):
        res["place_model"] = exp_place_model(o, tables, pay, art["lam2"], art["lam3"], heads)
    if run("drift"):
        res["odds_drift"] = exp_odds_drift()
        res["ev_replay"] = exp_ev_replay(art)
        res["late_move"] = exp_late_move(art)
        if res["late_move"]:      # the line keiba.predict uses to foresee the closing odds
            lm = res["late_move"]
            (ROOT / "models" / "late_move.json").write_text(json.dumps(
                {"coef": lm["coef"], "races": lm["races"], "days": lm["days"], "lead": 15}, indent=1) + "\n")
    res["takeaways"] = takeaways(res)
    write_report(res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
