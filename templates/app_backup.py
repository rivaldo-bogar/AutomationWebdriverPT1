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
@app.route('/process', methods=['POST','GET'])
def scraping_proces():
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        inp_link = request.form['link']
        inp_search = request.form['search']
        kata_ditemuka = 0
        hasil = []
        print(inp_link,type(inp_link))
        print(inp_search,type(inp_search))
        if request.method == "POST":
                try:
                    inp_search = inp_search.lower()
                    # 1. Buka Website
                    driver.get(inp_link)
                    # wait = WebDriverWait(driver,10)
                    # wait.until(EC.presence_of_all_elements_located(By.CLASS_NAME,"media__title"))
                    
                    jum_judul = 0
                    
                    awal_scroll = driver.execute_script("return document.body.scrollHeight")
                    while True:
                        #Scroll ke bawah
                        driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
                        #tunggu generate data dengan timesleep
                        time.sleep(2)
                        #inisialisasi ukuran scroll terbaru
                        akhir_scroll = driver.execute_script("return document.body.scrollHeight")
                        if akhir_scroll == awal_scroll:
                            print("sudah dibawah..")
                            break
                        awal_scroll = akhir_scroll
                    judul = driver.find_elements(By.CLASS_NAME,"media__title")   
                    for x in judul:  
                        print(f"\n{x.text} dengan tipe_data = {type(x.text)}")
                        if inp_search in x.text.lower():
                            kata_ditemuka +=1
                            print(f"{kata_ditemuka}). {x.text}")
                            hasil.append(x.text)
                        else:
                            pass
                            #print(f"kata tidak ditemuka")
                       
                except Exception as e:
                    pass
                finally:
                    
                    print(f"total kata {inp_search} : {kata_ditemuka}")
                    print(hasil)
                    time.sleep(5)
                    driver.quit()
                    
                return render_template('dashboard.html',hasil=hasil,kata_ditemuka=kata_ditemuka)
        
             
        return render_template('dashboard.html')
        

if __name__ == '__main__':
    # Debug=True agar server otomatis restart jika ada perubahan kode
    app.run(debug=True, port=5000)