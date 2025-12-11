import streamlit as st

#halaman utama
st.title('aplikasi perhitungan luas bangung datar')
st.header('ini buatan anak SI') 

menu = st.sidebar.selectbox ('Pilih aplikasi', ['luas persegi', 'luas segitiga', 'luas lingkaran', 'luas trapesium'])

if menu == 'luas persegi':
    st.write ('ini halaman untuk menghitung luas persegi')
    st.markdown('luas persegi panjang')
    st.image('https://imgix3.ruangguru.com/assets/miscellaneous/png_mslu6k_7468.png', caption='Gambar persegi')
    sisi = st.number_input('silahkan masukan angka sisi', min_value=0)
    if st.button('hitung'):
       luas = sisi * sisi
       st.write(f'Luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write ('ini halaman untuk menghitung luas segitiga')
    st.markdown('Luas segitiga')
    st.image('https://media.suara.com/pictures/970x544/2021/11/11/76640-rumus-luas-segitiga-jadijuaracom.jpg', caption='Gambar luas segitiga')
    alas = st.number_input('masukan angka alas segitiga', min_value=0)
    tinggi = st.number_input('masukan angka tinggi segitiga', min_value=0)
    if st.button('hitung'):
        luas = 0.5 * alas * tinggi
        st.write(f'Luas segitiga adalah {luas}')

elif menu == 'luas lingkaran':
    st.write('ini halaman untuk menghitung luas lingkaran')
    st.markdown('Luas lingkaran')
    st.image('https://assets.promediateknologi.id/crop/0x0:0x0/750x500/webp/photo/p1/305/2023/10/08/20231008_140453-920303607.png', caption='Gambar luas lingkaran')
    r = st.number_input('Silahkan masukkan jari-jari', min_value=0)
    if st.button('hitung'):
        luas = 3.14 * r * r
        st.write(f'luas lingkaran adalah {luas}')

elif menu == 'luas trapesium':
    st.write('ini halaman untuk menghitung luas trapesium')
    st.markdown('Luas trapesium')
    st.image('https://www.duniailkom.com/wp-content/uploads/2022/09/Luas-trapesium.png', caption='Gambar Luas Trapesium')
    a = st.number_input('Masukan panjang sisi sejajar pertama', min_value=0)
    b = st.number_input('Masukan panjang sisi sejajar kedua', min_value=0)
    tinggi = st.number_input('Masukan tinggi trapesium', min_value=0)
    if st.button('hitung'):
        luas = 0.5 * (a + b) * tinggi
        st.write(f'luas trapesium adalah {luas}')

