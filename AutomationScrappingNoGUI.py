from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time
import os

# --- INISIALISASI WAJIB ---    
options = Options()
options.add_argument("--start-maximized") # Buka layar penuh
options.add_argument("--disable-blink-features=AutomationControlled") # Hindari deteksi bot
#options.add_argument("--headless") # Aktifkan jika ingin berjalan tanpa muncul jendela

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def scraping_proces():
        try:
            input_user = str(input("Kata ingin dicari?"))
            input_user = input_user.lower()
            # 1. Buka Website
            driver.get("https://news.detik.com")
            time.sleep(2) # Jeda agar terlihat manusiawi
            judul = driver.find_elements(By.CLASS_NAME,"media__title")
            jum_judul = 0
            kata_ditemuka = 0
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
                 
            for x in judul:  
                #print(f"\n{x.text} dengan tipe_data = {type(x.text)}")
                if input_user in x.text.lower():
                     kata_ditemuka +=1
                     print(f"{kata_ditemuka}). {x.text}")
                else:
                     pass
                     #print(f"kata tidak ditemuka")

                jum_judul +=1   
        except Exception as e:
              pass
        finally:
              print(f"total semua judul : {jum_judul}")
              print(f"total kata {input_user} : {kata_ditemuka}")
              time.sleep(5)
              driver.quit()
if __name__ == "__main__":
    scraping_proces()