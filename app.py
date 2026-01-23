from flask import Flask, render_template, request,redirect,url_for,session,flash
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

app = Flask(__name__)
app.secret_key = 'valdodeveloper'

# --- INISIALISASI WAJIB ---    
options = Options()
options.add_argument("--start-maximized") # Buka layar penuh
options.add_argument("--disable-blink-features=AutomationControlled") # Hindari deteksi bot
options.add_argument("--headless") # Aktifkan jika ingin berjalan tanpa muncul jendela



# Route untuk halaman utama (form)
@app.route('/')
def home():
    return render_template('dashboard.html')


# ------------------- SCARAPING FUNCTION
@app.route('/process', methods=['POST'])
def scraping_proces():
    inp_search = request.form['search'].lower()
    kata_ditemukan = 0
    hasil_total = []

    # Konfigurasi Target (Mudah ditambah/ubah)
    target_websites = [
        {"url": "https://www.bbc.com/indonesia", "tag": "media__title"},
        {"url": "https://www.detik.com/", "tag": "media__title"},
        {"url": "https://www.kompas.com/", "tag": "article__title"}
    ]

    # Inisialisasi Driver di dalam Route (Fresh Instance)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        for site in target_websites:
            driver.get(site['url'])
            # Tunggu elemen pertama muncul sebagai tanda web sudah loading
            WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            
            # --- LOGIC SCROLL SAMPAI MENTOK BAWAH ---
            last_height = driver.execute_script("return document.body.scrollHeight")
            while True:
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)  # Jeda loading data baru
                new_height = driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height

            # --- PENGAMBILAN DATA SETELAH SCROLL SELESAI ---
            elemen_judul = driver.find_elements(By.CLASS_NAME, site['tag'])
            
            for x in elemen_judul:
                teks = x.text.strip()
                if teks and inp_search in teks.lower():
                    kata_ditemukan += 1
                    # Format: [NAMA WEB] Judul Berita
                    nama_web = site['url'].split('.')[1].upper()
                    hasil_total.append(f"[{nama_web}] {teks}")

    except Exception as e:
        print(f"Error pada sistem: {e}")
    
    finally:
        driver.quit() # Wajib tutup setelah semua website selesai di-loop

    return render_template('dashboard.html', hasil=hasil_total, kata_ditemukan=kata_ditemukan)
        

if __name__ == '__main__':
    # Debug=True agar server otomatis restart jika ada perubahan kode
    app.run(debug=True, port=5000)