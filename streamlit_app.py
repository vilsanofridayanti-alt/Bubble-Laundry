import streamlit as st
from supabase import create_client

# Pastikan URL tidak pakai /rest/v1/ di belakangnya
url = "https://supabase.co"
key = "sb_publishable_-lC9Yt2IWyvnmgINo7KPeQ_EPCeo..."  # <-- Ganti dengan Publishable key lengkap Anda
supabase = create_client(url, key)

st.title("🫧 Bubble Laundry")

response = supabase.table("services").select("*").execute()
st.subheader("Daftar Layanan")
st.table(response.data)
