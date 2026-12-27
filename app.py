
import streamlit as st
from supabase import create_client

st.set_page_config(
    page_title="MahalleCepte",
    page_icon="🏘️",
    layout="centered"
)

st.title("🏘️ MahalleCepte")
st.subheader("İstanbul'un mahalle esnafı ve hizmet platformu")

districts = [
    "Adalar", "Arnavutköy", "Ataşehir", "Avcılar",
    "Bağcılar", "Bahçelievler", "Bakırköy", "Başakşehir",
    "Bayrampaşa", "Beşiktaş", "Beykoz", "Beylikdüzü",
    "Beyoğlu", "Büyükçekmece", "Çatalca", "Çekmeköy",
    "Esenler", "Esenyurt", "Eyüpsultan", "Fatih",
    "Gaziosmanpaşa", "Güngören", "Kadıköy", "Kağıthane",
    "Kartal", "Küçükçekmece", "Maltepe", "Pendik",
    "Sancaktepe", "Sarıyer", "Silivri", "Sultanbeyli",
    "Sultangazi", "Şile", "Şişli", "Tuzla",
    "Ümraniye", "Üsküdar", "Zeytinburnu"
]

categories = [
    "Elektrikçi", "Tesisatçı", "Boyacı", "Temizlik",
    "Nakliyat", "Özel ders", "Kuaför", "Berber",
    "Tamirci", "Klima servisi", "Marangoz",
    "Bilgisayar tamiri", "Diğer"
]

try:
    supabase = create_client(
        st.secrets["SUPABASE_URL"],
        st.secrets["SUPABASE_ANON_KEY"]
    )
except Exception as e:
    st.error("Supabase bağlantı hatası: " + str(e))
    st.stop()

tab1, tab2 = st.tabs([
    "🔎 Hizmet Bul",
    "➕ İşletmeni Ekle"
])

with tab1:
    st.header("İstanbul'da hizmet bul")

    district = st.selectbox("İlçe seç", districts)
    category = st.selectbox("Hizmet seç", categories)

    if st.button("Hizmetleri Ara"):
        try:
            result = (
                supabase.table("providers")
                .select("*")
                .eq("district", district)
                .eq("category", category)
                .eq("status", "approved")
                .execute()
            )

            if result.data:
                for item in result.data:
                    st.subheader(item["business_name"])
                    st.write(item.get("description", ""))
                    st.write(
                        "📍",
                        item["district"],
                        item.get("neighborhood", "")
                    )

                    phone = item["phone"]
                    st.write("📞", phone)

                    whatsapp = item.get("whatsapp") or phone
                    digits = "".join(
                        c for c in whatsapp if c.isdigit()
                    )

                    if digits.startswith("0"):
                        digits = "90" + digits[1:]
                    elif digits.startswith("5"):
                        digits = "90" + digits

                    if digits:
                        st.link_button(
                            "WhatsApp ile iletişim",
                            "https://wa.me/" + digits
                        )

                    st.divider()
            else:
                st.info(
                    "Bu kategoride henüz onaylı işletme bulunamadı."
                )

        except Exception as e:
            st.error("Hizmetler alınamadı: " + str(e))

with tab2:
    st.header("İşletmeni MahalleCepte'ye ekle")

    with st.form("provider_form"):
        business_name = st.text_input("İşletme adı")
        category = st.selectbox(
            "Hizmet kategorisi",
            categories,
            key="new_category"
        )
        district = st.selectbox(
            "İlçe",
            districts,
            key="new_district"
        )
        neighborhood = st.text_input("Mahalle")
        description = st.text_area("İşletmeni kısaca tanıt")
        phone = st.text_input("Telefon numarası")
        whatsapp = st.text_input(
            "WhatsApp numarası (isteğe bağlı)"
        )

        submitted = st.form_submit_button("Başvuruyu gönder")

        if submitted:
            if not business_name.strip() or not phone.strip():
                st.warning(
                    "İşletme adı ve telefon zorunludur."
                )
            else:
                try:
                    supabase.table("providers").insert({
                        "business_name": business_name.strip(),
                        "category": category,
                        "district": district,
                        "neighborhood": neighborhood.strip(),
                        "description": description.strip(),
                        "phone": phone.strip(),
                        "whatsapp": whatsapp.strip() or phone.strip()
                    }).execute()

                    st.success(
                        "Başvurun alındı! Kontrolden sonra yayına alınacak."
                    )

                except Exception as e:
                    st.error(
                        "Başvuru gönderilemedi: " + str(e)
                    )

st.divider()
st.caption(
    "MahalleCepte © 2026 | İstanbul'un yerel hizmet ağı"
)
