
import streamlit as st

st.set_page_config(
    page_title="MahalleCepte",
    page_icon="🏘️",
    layout="centered"
)

st.title("🏘️ MahalleCepte")
st.subheader("Mahallendeki hizmetler bir tık uzağında!")

st.write("İstanbul'da güvenilir yerel hizmetleri keşfet.")

hizmetler = [
    {
        "isim": "Örnek Elektrik Ustası",
        "kategori": "Elektrikçi",
        "ilce": "Kadıköy"
    },
    {
        "isim": "Örnek Tesisat Ustası",
        "kategori": "Tesisatçı",
        "ilce": "Üsküdar"
    },
    {
        "isim": "Örnek Temizlik Hizmeti",
        "kategori": "Temizlik",
        "ilce": "Bakırköy"
    },
    {
        "isim": "Örnek Boyacı",
        "kategori": "Boyacı",
        "ilce": "Kadıköy"
    }
]

st.divider()

arama = st.text_input(
    "🔎 Hangi hizmeti arıyorsun?"
)

ilceler = [
    "Tüm ilçeler",
    "Kadıköy",
    "Üsküdar",
    "Bakırköy"
]

ilce = st.selectbox(
    "📍 İlçe seç",
    ilceler
)

kategoriler = [
    "Tüm kategoriler",
    "Elektrikçi",
    "Tesisatçı",
    "Temizlik",
    "Boyacı"
]

kategori = st.selectbox(
    "🛠️ Hizmet kategorisi",
    kategoriler
)

st.divider()
st.subheader("Yakınındaki hizmetler")

sonuclar = []

for usta in hizmetler:
    if ilce != "Tüm ilçeler" and usta["ilce"] != ilce:
        continue

    if kategori != "Tüm kategoriler" and usta["kategori"] != kategori:
        continue

    if arama and arama.lower() not in (
        usta["isim"] + usta["kategori"]
    ).lower():
        continue

    sonuclar.append(usta)

if sonuclar:
    for usta in sonuclar:
        with st.container(border=True):
            st.write("🛠️ **" + usta["isim"] + "**")
            st.write("Hizmet: " + usta["kategori"])
            st.write("📍 " + usta["ilce"])
            st.caption("Demo kaydı – gerçek işletme değildir.")
else:
    st.info("Aradığın hizmet bulunamadı.")

st.divider()

st.subheader("MahalleCepte")
st.write("Mahallendeki hizmetleri kolayca bul!")
st.caption("İlk demo sürümü • 2026")
