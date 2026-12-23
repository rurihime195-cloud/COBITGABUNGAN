import io
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Tugas 2 COBIT 5", layout="wide")

DOMAIN_FOKUS_M3 = ["APO", "BAI"]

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

MEDIKA = [
    ("EDM", "EDM-01", "Penetapan tujuan penggunaan SI sesuai penyimpanan & distribusi kesehatan", "Dokumen tujuan bisnis & kebijakan TI"),
    ("EDM", "EDM-02", "Evaluasi berkala manfaat SI bagi operasional", "Notulen rapat & laporan kinerja"),
    ("EDM", "EDM-03", "Identifikasi & pembahasan risiko TI", "Daftar risiko"),
    ("EDM", "EDM-04", "Penanggung jawab pengawasan pengelolaan & keamanan SI", "Struktur organisasi & surat tugas"),
    ("EDM", "EDM-05", "Pemantauan tindak lanjut masalah SI", "Laporan masalah"),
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
    ("DSS", "DSS-01", "SOP operasional & pemeliharaan SI", "SOP & jadwal maintenance"),
    ("DSS", "DSS-02", "Backup data persediaan, pesanan, & pengiriman terjadwal", "Log backup"),
    ("DSS", "DSS-03", "Uji pemulihan data backup berkala", "Catatan restore test"),
    ("DSS", "DSS-04", "Pencatatan & penyelesaian insiden", "Tiket insiden"),
    ("DSS", "DSS-05", "Audit trail aktivitas penting", "Log sistem"),
    ("DSS", "DSS-06", "Prosedur respons akun tidak sah / kebocoran data", "SOP insiden"),
    ("DSS", "DSS-07", "Layanan bantuan (helpdesk) pengguna", "Catatan helpdesk"),
    ("MEA", "MEA-01", "Indikator kinerja & keandalan SI", "KPI / laporan evaluasi"),
    ("MEA", "MEA-02", "Rekonsiliasi stok fisik vs sistem", "Berita acara stok opname"),
    ("MEA", "MEA-03", "Evaluasi kesesuaian dengan SOP & kebijakan", "Laporan kepatuhan"),
    ("MEA", "MEA-04", "Peninjauan log untuk perubahan tidak wajar", "Laporan review log"),
    ("MEA", "MEA-05", "Tindak lanjut temuan audit sampai tuntas", "Daftar temuan & bukti"),
    ("MEA", "MEA-06", "Laporan evaluasi berkala ke manajemen", "Laporan & notulen"),
]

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

st.title("Gabungan Tugas 2 COBIT 5")
c1, c2, c3, c4 = st.columns(4)
for col, nama in zip([c1, c2, c3, c4], ["Menu 1", "Menu 2", "Menu 3", "Laporan Hasil"]):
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
    st.subheader("Menu 3 — PT MedikaLogistik Nusantara (Fokus APO & BAI)")
    filter_domain = st.radio("Filter Domain:", ["APO & BAI"] + DOMAIN_FOKUS_M3, horizontal=True)

    df3_fokus = st.session_state.df3[st.session_state.df3["domain"].isin(DOMAIN_FOKUS_M3)].copy()
    if filter_domain != "APO & BAI":
        df3_tampil = df3_fokus[df3_fokus["domain"] == filter_domain].copy()
    else:
        df3_tampil = df3_fokus.copy()

    edited_m3 = st.data_editor(
        df3_tampil[["domain", "kode", "pertanyaan", "bukti_diharapkan", "skor", "bukti_aktual", "catatan"]],
        use_container_width=True,
        hide_index=True,
        disabled=["domain", "kode", "pertanyaan", "bukti_diharapkan"],
        column_config={
            "skor": st.column_config.NumberColumn("skor", min_value=1, max_value=5, step=1),
        },
        key=f"editor_m3_{filter_domain}"
    )

    if st.button("Simpan & Buka Laporan Hasil", type="primary"):
        for _, r in edited_m3.iterrows():
            mask = st.session_state.df3["kode"] == r["kode"]
            st.session_state.df3.loc[mask, ["skor", "bukti_aktual", "catatan"]] = [
                r["skor"], r["bukti_aktual"], r["catatan"]
            ]
        st.session_state.menu = "Laporan Hasil"
        st.rerun()

else:
    st.subheader("Laporan Hasil")
    tot1 = st.session_state.df1["skor"].sum()
    maks1 = len(st.session_state.df1) * 25
    m2_all = [x for v in st.session_state.m2.values() for x in v]
    lf = sum(1 for x in m2_all if x in ("L", "F"))

    df3_apo_bai = st.session_state.df3[st.session_state.df3["domain"].isin(DOMAIN_FOKUS_M3)]
    rata3 = df3_apo_bai["skor"].mean()

    k1, k2, k3 = st.columns(3)
    k1.metric("Menu 1", f"{tot1/maks1*100:.2f}%", f"{tot1}/{maks1}")
    k2.metric("Menu 2 (L+F)", f"{lf/len(m2_all)*100:.2f}%", f"{lf}/{len(m2_all)}")
    k3.metric("Menu 3 (APO & BAI)", f"{rata3:.2f} / 5.00")

    st.caption("Ringkasan per domain Menu 3 (APO & BAI):")
    rekap_m3 = df3_apo_bai.groupby("domain", as_index=False)["skor"].agg(jumlah_item="count", rata_rata="mean")
    rekap_m3["rata_rata"] = rekap_m3["rata_rata"].round(2)
    st.dataframe(rekap_m3, use_container_width=True, hide_index=True)

    txt = io.StringIO()
    txt.write(
        f"Laporan Gabungan ({date.today()})\n"
        f"Menu 1: {tot1}/{maks1} ({tot1/maks1*100:.2f}%)\n"
        f"Menu 2 L+F: {lf}/{len(m2_all)} ({lf/len(m2_all)*100:.2f}%)\n"
        f"Menu 3 (APO & BAI) Rata-rata: {rata3:.2f} / 5.00\n"
    )
    st.download_button("Unduh Laporan (.txt)", txt.getvalue().encode("utf-8"), "Laporan_Hasil.txt")
