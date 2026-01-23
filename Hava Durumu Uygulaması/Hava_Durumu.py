import requests
import os
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def profesyonel_grafik_getir(sehir):
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key:
        print("Hata: API anahtarı bulunamadı!")
        return

    base_url = "http://api.openweathermap.org/data/2.5/forecast"
    params = {'q': sehir, 'appid': api_key, 'units': 'metric', 'lang': 'tr'}
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        veri = response.json()
        
        sehir_adi = veri['city']['name']
        tahmin_listesi = veri['list']
        
        zamanlar = []
        sicakliklar = []
        
        print(f"\n📊 {sehir_adi} Verileri İşleniyor...")
        
        for tahmin in tahmin_listesi:
            dt_txt = tahmin['dt_txt']
            sicaklik = tahmin['main']['temp']
            dt_obj = datetime.strptime(dt_txt, "%Y-%m-%d %H:%M:%S")
            zamanlar.append(dt_obj)
            sicakliklar.append(sicaklik)

        # --- PROFESYONEL GRAFİK AYARLARI ---
        
        # 1. Grafik penceresini oluştur (fig nesnesini burada alıyoruz)
        fig, ax = plt.subplots(figsize=(14, 7))

        # ---> YENİ EKLENEN SATIR <---
        # Pencere başlığını (Figure 1 yazan yeri) buradan değiştiriyoruz.
        fig.canvas.manager.set_window_title(f"Hava Durumu Analizi - {sehir_adi}")
        # ---------------------------
        
        # 2. Çizgi ve Noktalar
        ax.plot(zamanlar, sicakliklar, color='tab:blue', marker='o', linestyle='-', linewidth=2, markersize=5, label='Sıcaklık')
        
        # 3. Altını doldur
        ax.fill_between(zamanlar, sicakliklar, color='tab:blue', alpha=0.2)
        
        # 4. X EKSENİ AYARLARI
        myFmt = mdates.DateFormatter('%d.%m %H:%M')
        ax.xaxis.set_major_formatter(myFmt)
        ax.xaxis.set_major_locator(mdates.HourLocator(interval=3))
        plt.setp(ax.get_xticklabels(), rotation=45, ha="right", fontsize=9)
        
        # 5. Başlık ve Etiketler (Grafiğin içindeki başlık)
        plt.title(f"{sehir_adi} - 5 Günlük Detaylı Sıcaklık Analizi", fontsize=14, fontweight='bold')
        plt.ylabel("Sıcaklık (°C)", fontsize=12)
        plt.xlabel("Tarih ve Saat", fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        
        print("✅ Grafik oluşturuldu! Pencere açılıyor...")
        plt.show()

    except Exception as e:
        print(f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    sehir_girdisi = input("Şehir giriniz: ")
    profesyonel_grafik_getir(sehir_girdisi)