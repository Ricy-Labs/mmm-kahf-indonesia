"""Dashboard MMM Kahf Indonesia.

Dashboard ini hanya MEMBACA hasil yang sudah disimpan di results/ dan data/processed/.
Tidak ada sampling MCMC di sini (hosting gratis tidak cocok untuk itu).
Untuk fit ulang model, lihat scripts/run_experiments.py dan README.
"""
import json
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
FINAL_TAG = "multiplicative_trend_ta97"

CHANNEL_LABEL = {
    "influencer_S": "Influencer",
    "instagram_ads_S": "Instagram Ads",
    "marketplace_ads_S": "Marketplace Ads",
    "tiktok_ads_S": "TikTok Ads",
    "offline_activation_S": "Aktivasi Offline",
}

st.set_page_config(page_title="MMM Kahf Indonesia", page_icon="📊", layout="wide")


@st.cache_data
def load_channels(tag: str) -> pd.DataFrame:
    df = pd.read_csv(RESULTS / f"channel_results_{tag}.csv")
    df["Channel"] = df["channel"].map(CHANNEL_LABEL)
    return df


@st.cache_data
def load_summary(tag: str) -> dict:
    return json.loads((RESULTS / f"summary_{tag}.json").read_text(encoding="utf-8"))


@st.cache_data
def load_comparison() -> pd.DataFrame:
    return pd.read_csv(RESULTS / "comparison_models.csv")


def pct(x: float, nd: int = 1) -> str:
    return f"{x * 100:.{nd}f}%".replace(".", ",")


def num(x: float, nd: int = 1) -> str:
    return f"{x:.{nd}f}".replace(".", ",")


def interval_chart(df, est, lo, hi, true, title, fmt, in_hdi):
    """Titik estimasi + garis interval (HDI) + penanda nilai benar."""
    d = df[["Channel", est, lo, hi, true, in_hdi]].copy()
    d.columns = ["Channel", "Estimasi", "Bawah", "Atas", "Benar", "Masuk"]
    d["Status"] = d["Masuk"].map({True: "Benar di dalam interval", False: "Benar di luar interval"})
    order = list(d.sort_values("Estimasi", ascending=False)["Channel"])
    base = alt.Chart(d).encode(y=alt.Y("Channel:N", sort=order, title=None))
    rule = base.mark_rule(size=4, opacity=0.5).encode(
        x=alt.X("Bawah:Q", title=title, axis=alt.Axis(format=fmt)), x2="Atas:Q",
        color=alt.Color("Status:N", scale=alt.Scale(
            domain=["Benar di dalam interval", "Benar di luar interval"],
            range=["#2a9d8f", "#e76f51"]), legend=alt.Legend(orient="bottom", title=None)),
    )
    est_pt = base.mark_circle(size=140, color="#264653").encode(
        x="Estimasi:Q", tooltip=["Channel", alt.Tooltip("Estimasi:Q", format=fmt),
                                  alt.Tooltip("Bawah:Q", format=fmt), alt.Tooltip("Atas:Q", format=fmt)])
    true_pt = base.mark_point(shape="diamond", size=170, filled=True, color="#e9c46a",
                              stroke="#333", strokeWidth=1).encode(
        x="Benar:Q", tooltip=["Channel", alt.Tooltip("Benar:Q", format=fmt)])
    return (rule + est_pt + true_pt).properties(height=260)


# ------------------------------------------------------------------ header
st.title("Marketing Mix Modeling: Kahf Indonesia")
st.caption("Model Bayesian (PyMC-Marketing) untuk mengukur kontribusi tiap channel terhadap penjualan.")
st.warning(
    "**Data ini simulasi**, bukan data bisnis nyata. Fungsi dashboard ini menunjukkan alur kerja MMM "
    "dan seberapa baik model menemukan kembali parameter yang sengaja ditanam di data. "
    "Hasilnya **tidak boleh dipakai sebagai dasar keputusan budget**."
)

ch = load_channels(FINAL_TAG)
sm = load_summary(FINAL_TAG)

with st.sidebar:
    st.header("Pengaturan")
    season = st.radio(
        "Pembanding nilai benar",
        ["Dengan pengali musim", "Tanpa pengali musim"],
        help="Di simulasi, efek musim (Ramadan, Harbolnas, payday, weekend) mengalikan penjualan. "
             "Bagian itu bisa dihitung ke channel atau tidak, jadi nilai benarnya ada dua versi.",
    )
    k = "with_season" if season.startswith("Dengan") else "no_season"
    st.markdown("**Model:** multiplikatif + tren, `target_accept = 0.97`")
    st.markdown("**Interval:** HDI 94%")
    st.caption("Sumber: `results/channel_results_multiplicative_trend_ta97.csv`")

cols = {
    "with_season": ("true_share_with_season", "true_roi_with_season", "share_in_hdi_with_season", "roi_in_hdi_with_season"),
    "no_season": ("true_share_no_season", "true_roi_no_season", "share_in_hdi_no_season", "roi_in_hdi_no_season"),
}[k]
t_share, t_roi, in_share, in_roi = cols
crit = sm["criteria"][k]
diag = sm["diagnostics"]

# ------------------------------------------------------------------ tiles
c1, c2, c3, c4 = st.columns(4)
c1.metric("R² (in-sample)", num(diag["r2_in_sample"], 3))
c2.metric("MAPE (in-sample)", f'{num(diag["mape_in_sample_pct"], 1)}%')
c3.metric("Total share media (estimasi)", pct(crit["total_share_est"]),
          delta=f'{num((crit["total_share_est"] - crit["total_share_true"]) * 100, 1)} poin vs benar', delta_color="off")
c4.metric("Channel dalam interval", f'{crit["n_channel_dalam_hdi"]} dari 5')

st.info(
    "**Cara baca:** titik gelap = estimasi model, garis = rentang yang masuk akal (interval kredibel 94%), "
    "berlian kuning = nilai benar yang ditanam di simulasi. Garis hijau berarti nilai benar tertangkap interval, "
    "merah berarti meleset."
)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Share kontribusi", "ROI", "Estimasi vs benar", "Perbandingan model", "Limitasi & istilah"]
)

# ------------------------------------------------------------------ share
with tab1:
    st.subheader("Share kontribusi per channel")
    st.altair_chart(interval_chart(ch, "est_share", "share_hdi_low", "share_hdi_high", t_share,
                                   "Share dari total penjualan", ".0%", in_share), width="stretch")
    t = ch[["Channel", "est_share", "share_hdi_low", "share_hdi_high", t_share]].copy()
    t.columns = ["Channel", "Estimasi", "HDI bawah", "HDI atas", "Benar"]
    st.dataframe(t.style.format({c: "{:.1%}" for c in t.columns[1:]}), hide_index=True, width="stretch")
    st.caption("TikTok punya interval sangat lebar (hampir 0% sampai 22%), jadi estimasi titiknya jangan dibaca sebagai angka pasti.")

# ------------------------------------------------------------------ roi
with tab2:
    st.subheader("ROI per channel")
    st.altair_chart(interval_chart(ch, "est_roi", "roi_hdi_low", "roi_hdi_high", t_roi,
                                   "ROI (kontribusi dibagi total spend channel)", ".1f", in_roi), width="stretch")
    t = ch[["Channel", "est_roi", "roi_hdi_low", "roi_hdi_high", t_roi]].copy()
    t.columns = ["Channel", "Estimasi", "HDI bawah", "HDI atas", "Benar"]
    st.dataframe(t.style.format({c: "{:.1f}" for c in t.columns[1:]}), hide_index=True, width="stretch")
    st.caption("ROI di sini angka kasar (kontribusi dibagi total spend), bukan ROI inkremental murni.")

# ------------------------------------------------------------------ error
with tab3:
    st.subheader("Seberapa meleset estimasinya?")
    e = ch[["Channel", "est_share", t_share, "est_roi", t_roi, in_share]].copy()
    e["Selisih share (poin)"] = (e["est_share"] - e[t_share]) * 100
    e["Selisih ROI"] = e["est_roi"] - e[t_roi]
    e["Benar di dalam interval?"] = e[in_share].map({True: "Ya", False: "Tidak"})
    show = e[["Channel", "Selisih share (poin)", "Selisih ROI", "Benar di dalam interval?"]]
    st.dataframe(show.style.format({"Selisih share (poin)": "{:+.1f}", "Selisih ROI": "{:+.1f}"}),
                 hide_index=True, width="stretch")

    worst = e.reindex(e["Selisih share (poin)"].abs().sort_values(ascending=False).index).iloc[0]
    st.markdown(
        f"- Total media terbaca **{num(abs(crit['total_share_est'] - crit['total_share_true']) * 100, 1)} poin** "
        f"lebih kecil dari yang sebenarnya.\n"
        f"- Channel paling meleset: **{worst['Channel']}** ({worst['Selisih share (poin)']:+.1f} poin share).\n"
        "- Dugaan penyebab (dari `docs/error_analysis.md`): efek channel yang hampir konstan sepanjang tahun "
        "sulit dibedakan dari baseline, sehingga sebagian terserap ke intercept dan tren."
    )

    st.subheader("Kriteria kelayakan")
    label = {
        "1_diagnostik_sehat": "K1. Diagnostik sampling sehat (0 divergences, r_hat < 1,01)",
        "2_share_dalam_hdi_>=4_dari_5": "K2. Nilai benar masuk interval untuk minimal 4 dari 5 channel",
        "3_total_share_+-5pt": "K3. Total share media dalam ±5 poin dari nilai benar",
        "4_urutan_roi_ekstrem": "K4. Urutan ROI ekstrem (tertinggi/terendah) benar",
    }
    for key, text in label.items():
        st.markdown(f"{'✅' if crit[key] else '❌'} {text}")
    st.error(
        "Karena K2 dan K3 belum lolos, **peringkat antar-channel belum bisa dipercaya**. "
        "Misalnya model menyarankan mengurangi Instagram, padahal di simulasi ROI-nya di atas rata-rata."
    )

# ------------------------------------------------------------------ models
with tab4:
    st.subheader("Perbandingan varian model")
    cmp = load_comparison()
    keep = ["model", "divergences", "max_r_hat", "min_ess_bulk", "r2_in_sample",
            "total_share_est_%", "MAE_share_dgn_musim_pt", "MAE_roi_dgn_musim", "channel_dlm_hdi_dgn_musim"]
    t = cmp[keep].rename(columns={
        "model": "Model", "divergences": "Divergences", "max_r_hat": "r_hat maks",
        "min_ess_bulk": "ESS min", "r2_in_sample": "R²", "total_share_est_%": "Total share est. (%)",
        "MAE_share_dgn_musim_pt": "MAE share (poin)", "MAE_roi_dgn_musim": "MAE ROI",
        "channel_dlm_hdi_dgn_musim": "Channel dlm interval"})
    st.dataframe(t, hide_index=True, width="stretch")
    st.markdown(
        "Model final **multiplikatif + tren, target_accept 0,97** dipilih karena paling akurat di antara varian "
        "yang diagnostiknya sehat. Varian saturasi Hill **tidak konvergen** (r_hat 1,18, ESS 9) dan tidak dipakai."
    )

# ------------------------------------------------------------------ limits
with tab5:
    st.subheader("Limitasi")
    st.markdown(
        "- **Bukan inferensi kausal.** Model belajar pola dari data historis, jadi selalu ada ketidakpastian. "
        "Hasil dilaporkan sebagai rentang.\n"
        "- **Data simulasi.** Pola yang ditemukan mencerminkan asumsi yang kami tanam, bukan perilaku pasar nyata.\n"
        "- **Hanya satu tahun data.** Ramadan dan Harbolnas muncul sekali, jadi efek musiman sulit dipisahkan "
        "dari tren atau channel yang kebetulan naik di waktu sama.\n"
        "- **Bergantung pada variabel kontrol.** Faktor yang tidak masuk model bisa menggeser kontribusi channel."
    )
    st.subheader("Istilah")
    st.markdown(
        "- **Adstock:** efek iklan tidak langsung hilang setelah tayang, tapi memudar pelan di hari-hari berikutnya.\n"
        "- **Saturasi:** makin besar budget, tambahan penjualan makin kecil karena audiens sudah jenuh.\n"
        "- **Interval kredibel (HDI 94%):** rentang tempat nilai sebenarnya kemungkinan besar berada. "
        "Makin lebar, makin tidak pasti.\n"
        "- **Share:** porsi penjualan yang dikaitkan ke sebuah channel. **ROI:** kontribusi dibagi spend."
    )
