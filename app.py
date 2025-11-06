import streamlit as st

#sidebar untuk navigasi
page = st.sidebar.selectbox("Pilih Halaman", ["Beranda", "Tentang", "Kontak"])

# halaman home
if page == "Beranda":
    st.title("Selamat Datang di Aplikasi Streamlit Saya!")
    st.write("Ini adalah halaman beranda aplikasi.")
    st.image("https://via.placeholder.com/600x200.png?text=Gambar+Beranda", caption="Gambar Beranda")
    
# Halaman About
elif page == "Tentang":
    st.title("Tentang Aplikasi Ini")
    st.write("Aplikasi ini dibuat menggunakan Streamlit untuk demonstrasi sederhana.")
    st.image("https://via.placeholder.com/600x200.png?text=Gambar+Tentang", caption="Gambar Tentang")