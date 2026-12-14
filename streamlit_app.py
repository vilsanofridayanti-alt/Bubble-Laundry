import streamlit as st
from supabase import create_client

# Koneksi Supabase
url = "https://supabase.co"
key = "TEMPEL_PUBLISHABLE_KEY_ANDA_DI_SINI"
supabase = create_client(url, key)

st.title("🫧 Bubble Laundry")

# Ambil data layanan dari Supabase
response = supabase.table("services").select("*").execute()
st.subheader("Daftar Layanan")
st.table(response.data)
