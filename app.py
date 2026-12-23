import io
from datetime import date
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Tugas 2 COBIT 5", layout="wide")

PROSES_TERATE = [
    ("EDM01", "Ensure Governance Framework Setting and Maintenance", "EDM"),
    ("EDM02", "Ensure Benefits Delivery", "EDM"),
    ("EDM03", "Ensure Risk Optimisation", "EDM"),
    ("EDM04", "Ensure Resource Optimisation", "EDM"),
    ("EDM05", "Ensure Stakeholder Transparency", "EDM"),
    ("APO01", "Manage the IT Management Framework", "APO"),
    ("APO02", "Manage Strategy", "APO"),
    ("APO03", "Manage Enterprise Architecture", "APO"),
    ("APO04", "Manage Innovation", "APO"),
    ("APO05", "Manage Portfolio", "APO"),
    ("APO06", "Manage Budget and Costs", "APO"),
    ("APO07", "Manage Human Resources", "APO"),
    ("APO08", "Manage Relationships", "APO"),
    ("APO09", "Manage Service Agreements", "APO"),
    ("APO10", "Manage Suppliers", "APO"),
    ("APO11", "Manage Quality", "APO"),
    ("APO12", "Manage Risk", "APO"),
    ("APO13", "Manage Security", "APO"),
    ("BAI01", "Manage Programmes and Projects", "BAI"),
    ("BAI02", "Manage Requirements Definition", "BAI"),
    ("BAI03", "Manage Solutions Identification and Build", "BAI"),
    ("BAI04", "Manage Availability and Capacity", "BAI"),
    ("BAI05", "Manage Organisational Change Enablement", "BAI"),
    ("BAI06", "Manage Changes", "BAI"),
    ("BAI07", "Manage Change Acceptance and Transitioning", "BAI"),
    ("BAI08", "Manage Knowledge", "BAI"),
    ("BAI09", "Manage Assets", "BAI"),
    ("BAI10", "Manage Configuration", "BAI"),
    ("DSS01", "Manage Operations", "DSS"),
    ("DSS02", "Manage Service Requests and Incidents", "DSS"),
    ("DSS03", "Manage Problems", "DSS"),
    ("DSS04", "Manage Continuity", "DSS"),
    ("DSS05", "Manage Security Services", "DSS"),
    ("DSS06", "Manage Business Process Controls", "DSS"),
    ("MEA01", "Monitor, Evaluate and Assess Performance and Conformance", "MEA"),
    ("MEA02", "Monitor, Evaluate and Assess the System of Internal Control", "MEA"),
    ("MEA03", "Monitor, Evaluate and Assess Compliance With External Requirements", "MEA"),
]

EDM03 = {
    "EDM03.01 - Evaluate Risk Management": [
        "Organisasi mengidentifikasi risiko terkait TI.",
        "Organisasi menganalisis dampak risiko TI.",
        "Organisasi menentukan tingkat toleransi risiko TI.",
    ],
    "EDM03.02 - Direct Risk Management": [
        "Organisasi menetapkan arahan pengelolaan risiko TI.",
        "Organisasi menentukan tanggung jawab pengelolaan risiko.",
        "Organisasi memastikan tindakan penanganan risiko dilakukan.",
    ],
    "EDM03.03 - Monitor Risk Management": [
        "Organisasi memantau perubahan risiko TI.",
        "Organisasi mengevaluasi efektivitas penanganan risiko.",
        "Organisasi melaporkan kondisi risiko TI secara berkala.",
    ],
}

NPLF = {"N": "Not Achieved", "P": "Partially Achieved", "L": "Largely Achieved", "F": "Fully Achieved"}
BOBOT_NPLF = {"N": 0, "P": 1, "L": 2, "F": 3}

MEDIKA = [
    ("APO", "APO-01", "Rencana pengembangan & pengelolaan SI logistik kesehatan", "Rencana kerja TI"),
    ("APO", "APO-02", "Kejelasan tanggung jawab gudang, distribusi, keuangan, & admin TI", "Uraian tugas"),
    ("APO", "APO-03", "Hak akses pengguna sesuai tugas", "Matriks hak akses"),
    ("APO", "APO-04", "Prosedur identifikasi, nilai, & tangani risiko TI", "Dokumen manajemen risiko"),
    ("APO", "APO-05", "Perencanaan perangkat, jaringan, & kompetensi pengguna", "Inventaris & catatan pelatihan"),
    ("APO", "APO-06", "Kebijakan tertulis keamanan informasi & penggunaan sistem", "Kebijakan & SOP"),
    ("BAI", "BAI-01", "Dokumentasi kebutuhan sebelum perubahan SI", "BRD / Change Request"),
    ("BAI", "BAI-02", "Persetujuan pihak berwenang untuk setiap perubahan", "Form approval"),
    ("BAI", "BAI-03", "Pengujian sistem sebelum operasional", "UAT / hasil uji"),
    ("BAI", "BAI-04", "Pengujian data batch, kedaluwarsa, & persediaan", "Rekonsiliasi data"),
    ("BAI", "BAI-05", "Pembaruan dokumentasi setelah perubahan", "Dokumentasi teknis"),
    ("BAI", "BAI-06", "Prosedur rollback jika gagal deploy", "Prosedur pemulihan"),
]

DSS02_DEFAULT = [
    {"process": "DSS02", "attribute": "PA1.1", "name": "Process Performance", "percentage": 72, "evidence": "SIMULASI: contoh penilaian proses penanganan permintaan"},
    {"process": "DSS02", "attribute": "PA2.1", "name": "Performance Management", "percentage": 58, "evidence": "SIMULASI: contoh pengelolaan kinerja proses"},
    {"process": "DSS02", "attribute": "PA2.2", "name": "Work Product Management", "percentage": 55, "evidence": "SIMULASI: contoh pengelolaan catatan/dokumen proses"},
    {"process": "DSS02", "attribute": "PA3.1", "name": "Process Definition", "percentage": 30, "evidence": "SIMULASI: contoh definisi proses"},
    {"process": "DSS02", "attribute": "PA3.2", "name": "Process Deployment", "percentage": 25, "evidence": "SIMULASI: contoh penerapan proses"},
    {"process": "DSS02", "attribute": "PA4.1", "name": "Process Measurement", "percentage": 0, "evidence": "SIMULASI: belum ada bukti pengukuran"},
    {"process": "DSS02", "attribute": "PA4.2", "name": "Process Control", "percentage": 0, "evidence": "SIMULASI: belum ada bukti pengendalian kuantitatif"},
    {"process": "DSS02", "attribute": "PA5.1", "name": "Process Innovation", "percentage": 0, "evidence": "SIMULASI: belum ada bukti inovasi proses"},
    {"process": "DSS02", "attribute": "PA5.2", "name": "Process Optimization", "percentage": 0, "evidence": "SIMULASI: belum ada bukti optimasi proses"},
]


def rating_pam(persen):
    if persen <= 15:
        return "N", "Not Achieved"
    if persen <= 50:
        return "P", "Partially Achieved"
    if persen <= 85:
        return "L", "Largely Achieved"
    return "F", "Fully Achieved"


def hitung_capability_level(frame):
    rating = dict(zip(frame["attribute"], frame["rating"]))
    if rating.get("PA1.1") not in ("L", "F"):
        return 0
    level = 1
    syarat = {
        2: (["PA1.1"], ["PA2.1", "PA2.2"]),
        3: (["PA1.1", "PA2.1", "PA2.2"], ["PA3.1", "PA3.2"]),
        4: (["PA1.1", "PA2.1", "PA2.2", "PA3.1", "PA3.2"], ["PA4.1", "PA4.2"]),
        5: (["PA1.1", "PA2.1", "PA2.2", "PA3.1", "PA3.2", "PA4.1", "PA4.2"], ["PA5.1", "PA5.2"]),
    }
    for target, (atribut_bawah, atribut_target) in syarat.items():
        bawah_ok = all(rating.get(a) == "F" for a in atribut_bawah)
        target_ok = all(rating.get(a) in ("L", "F") for a in atribut_target)
        if bawah_ok and target_ok:
            level = target
        else:
            break
    return level


def evaluasi_dss02(df):
    out = df.copy()
    out["percentage"] = pd.to_numeric(out["percentage"], errors="coerce").fillna(0).clip(0, 100)
    ratings = out["percentage"].apply(rating_pam)
    out["rating"] = [r[0] for r in ratings]
    out["keterangan_rating"] = [r[1] for r in ratings]
    level = hitung_capability_level(out)
    return out, level


if "menu" not in st.session_state:
    st.session_state.menu = "Menu 1"
if "df1" not in st.session_state:
    st.session_state.df1 = pd.DataFrame([{"kode": k, "proses": n, "domain": d, "skor": 15} for k, n, d in PROSES_TERATE])
if "m2" not in st.session_state:
    st.session_state.m2 = {p: ["P"] * len(q) for p, q in EDM03.items()}
if "df3" not in st.session_state:
    st.session_state.df3 = pd.DataFrame([
        {"domain": d, "kode": c, "pertanyaan": q, "bukti_diharapkan": e, "skor": 3, "bukti_aktual": "", "catatan": ""}
        for d, c, q, e in MEDIKA
    ])
if "df4" not in st.session_state:
    st.session_state.df4 = pd.DataFrame(DSS02_DEFAULT)

st.title("Gabungan Tugas 2 COBIT 5")
menus = ["Menu 1", "Menu 2", "Menu 3", "Menu 4 (DSS02)", "Laporan Hasil"]
cols = st.columns(len(menus))
for col, nama in zip(cols, menus):
    if col.button(nama, use_container_width=True, type="primary" if st.session_state.menu == nama else "secondary"):
        st.session_state.menu = nama
        st.rerun()

st.divider()

if st.session_state.menu == "Menu 1":
    st.subheader("Menu 1 — CV Terate Outdoor Kudus (37 Proses)")
    edited = st.data_editor(st.session_state.df1, use_container_width=True, hide_index=True)
    if st.button("Simpan & Lanjut Menu 2", type="primary"):
        st.session_state.df1 = edited
        st.session_state.menu = "Menu 2"
        st.rerun()

elif st.session_state.menu == "Menu 2":
    st.subheader("Menu 2 — Evaluasi EDM03 (N/P/L/F)")
    baru = {}
    for proses, items in EDM03.items():
        st.write(f"**{proses}**")
        vals = []
        for i, q in enumerate(items):
            vals.append(
                st.selectbox(
                    f"{i+1}. {q}",
                    ["N", "P", "L", "F"],
                    index=["N", "P", "L", "F"].index(st.session_state.m2[proses][i]),
                    format_func=lambda x: f"{x} - {NPLF[x]}",
                    key=f"{proses}_{i}"
                )
            )
        baru[proses] = vals
    if st.button("Simpan & Lanjut Menu 3", type="primary"):
        st.session_state.m2 = baru
        st.session_state.menu = "Menu 3"
        st.rerun()

elif st.session_state.menu == "Menu 3":
    st.subheader("Menu 3 — PT MedikaLogistik Nusantara (APO & BAI)")
    kode = st.selectbox("Kode", st.session_state.df3["kode"].tolist())
    idx = st.session_state.df3.index[st.session_state.df3["kode"] == kode][0]
    row = st.session_state.df3.loc[idx]
    st.info(f"[{row['domain']}] {row['pertanyaan']} — Bukti: {row['bukti_diharapkan']}")
    skor = st.slider("Skor", 1, 5, int(row["skor"]), key=f"skor_{kode}")
    bukti = st.text_input("Bukti Aktual", str(row["bukti_aktual"]), key=f"bukti_{kode}")
    catatan = st.text_input("Catatan Auditor", str(row["catatan"]), key=f"catatan_{kode}")
    if st.button("Simpan & Lanjut Menu 4", type="primary"):
        st.session_state.df3.loc[idx, ["skor", "bukti_aktual", "catatan"]] = [skor, bukti, catatan]
        st.session_state.menu = "Menu 4 (DSS02)"
        st.rerun()

elif st.session_state.menu == "Menu 4 (DSS02)":
    st.subheader("Menu 4 — Simulasi Audit COBIT 5: Peminjaman Gedung Auditorium (DSS02)")
    st.caption("Skala PAM: N = 0–15%, P = >15–50%, L = >50–85%, F = >85–100%.")

    up = st.file_uploader("Opsional: unggah CSV (data_simulasi_dss02.csv)", type=["csv"])
    if up is not None:
        df_up = pd.read_csv(up)
        expected_cols = {"process", "attribute", "name", "percentage", "evidence"}
        if expected_cols.issubset(df_up.columns):
            st.session_state.df4 = df_up[list(expected_cols)].copy()
        else:
            st.warning("Kolom CSV belum sesuai (perlu: process, attribute, name, percentage, evidence).")

    edited4 = st.data_editor(
        st.session_state.df4,
        use_container_width=True,
        hide_index=True,
        column_config={
            "percentage": st.column_config.NumberColumn("percentage", min_value=0, max_value=100, step=1)
        },
    )

    df4_eval, level4 = evaluasi_dss02(edited4)
    st.metric("Capability Level Simulasi (DSS02)", f"Level {level4}")
    st.dataframe(
        df4_eval[["attribute", "name", "percentage", "rating", "keterangan_rating", "evidence"]],
        use_container_width=True,
        hide_index=True,
    )

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(df4_eval["attribute"], df4_eval["percentage"])
    ax.set_ylim(0, 100)
    ax.set_xlabel("Process Attribute")
    ax.set_ylabel("Pencapaian (%)")
    ax.set_title("Simulasi Penilaian Atribut COBIT 5 - DSS02")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

    st.info(
        "Catatan laporan: seluruh angka pada data contoh bersifat simulasi untuk mendemonstrasikan cara kerja "
        "PAM & capability level COBIT 5, bukan kesimpulan audit nyata."
    )

    if st.button("Simpan & Buka Laporan Hasil", type="primary"):
        st.session_state.df4 = edited4
        st.session_state.menu = "Laporan Hasil"
        st.rerun()

else:
    st.subheader("Laporan Hasil")
    tot1 = st.session_state.df1["skor"].sum()
    maks1 = len(st.session_state.df1) * 25

    m2_all = [x for v in st.session_state.m2.values() for x in v]
    jml_n = sum(1 for x in m2_all if x == "N")
    jml_p = sum(1 for x in m2_all if x == "P")
    jml_l = sum(1 for x in m2_all if x == "L")
    jml_f = sum(1 for x in m2_all if x == "F")
    skor2 = sum(BOBOT_NPLF.get(x, 0) for x in m2_all)
    maks2 = len(m2_all) * max(BOBOT_NPLF.values())
    persen2 = (skor2 / maks2 * 100) if maks2 else 0.0

    rata3 = st.session_state.df3["skor"].mean()
    df4_eval, level4 = evaluasi_dss02(st.session_state.df4)
    rata4 = df4_eval["percentage"].mean()

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Menu 1", f"{tot1/maks1*100:.2f}%", f"{tot1}/{maks1}")
    k2.metric("Menu 2 (N/P/L/F)", f"{persen2:.2f}%", f"Skor {skor2}/{maks2} (N:{jml_n} P:{jml_p} L:{jml_l} F:{jml_f})")
    k3.metric("Menu 3 (APO & BAI)", f"{rata3:.2f} / 5.00")
    k4.metric("Menu 4 (DSS02)", f"Level {level4}", f"Rata-rata {rata4:.2f}%")

    txt = io.StringIO()
    txt.write(
        f"Laporan Gabungan ({date.today()})\n"
        f"Menu 1: {tot1}/{maks1} ({tot1/maks1*100:.2f}%)\n"
        f"Menu 2 (N/P/L/F): {skor2}/{maks2} ({persen2:.2f}%) | N:{jml_n}, P:{jml_p}, L:{jml_l}, F:{jml_f}\n"
        f"Menu 3 (APO & BAI) Rata-rata: {rata3:.2f} / 5.00\n"
        f"Menu 4 (DSS02 Simulasi): Capability Level {level4} (Rata-rata {rata4:.2f}%)\n"
    )
    st.download_button("Unduh Laporan (.txt)", txt.getvalue().encode("utf-8"), "Laporan_Hasil.txt")
