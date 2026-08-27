import streamlit as st

# ---------------------------------------------------
# Tajuk Aplikasi
# ---------------------------------------------------
st.title("Kalkulator BMI Klinik")
st.write("Sila masukkan berat dan tinggi pesakit untuk mengira BMI.")

# ---------------------------------------------------
# Input Pengguna
# Nota: st.text_input digunakan (bukan st.number_input) supaya
# staf boleh memasukkan sebarang teks, membolehkan ValueError
# ditangkap apabila huruf/abjad dimasukkan.
# ---------------------------------------------------
berat_input = st.text_input("Berat (kg)")
tinggi_input = st.text_input("Tinggi (meter)")

if st.button("Kira BMI"):
    try:
        # Tukar input teks kepada nombor (float)
        # Jika pengguna masukkan abjad, ValueError akan berlaku
        berat = float(berat_input)
        tinggi = float(tinggi_input)

        # Pengiraan BMI
        # Jika tinggi = 0.0, ZeroDivisionError akan berlaku
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        st.error("Ralat: Sila masukkan nilai nombor yang sah untuk berat dan tinggi (bukan huruf/abjad).")

    except ZeroDivisionError:
        st.error("Ralat: Tinggi tidak boleh bernilai 0. Sila masukkan nilai tinggi yang sah.")

    except Exception as e:
        st.error(f"Ralat tidak dijangka telah berlaku: {e}")

    else:
        # Dilaksanakan hanya jika TIADA ralat berlaku
        st.success(f"BMI pesakit ialah: {bmi:.2f}")

    finally:
        # Sentiasa dilaksanakan, sama ada berjaya atau gagal
        st.info("Sistem selesai memproses permintaan anda.")

# ---------------------------------------------------
# Bahagian Fail I/O: Papar Rekod Lama
# Mensimulasikan FileNotFoundError
# ---------------------------------------------------
st.divider()
st.subheader("Rekod Pesakit")

if st.button("Papar Rekod Lama"):
    try:
        with open("rekod_pesakit.txt", "r") as fail:
            kandungan = fail.read()
            st.text(kandungan)

    except FileNotFoundError:
        st.warning("Fail rekod belum diwujudkan.")