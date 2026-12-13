# 🌤️ Python Hava Durumu Uygulaması

Bu proje, Python ve OpenWeatherMap API kullanılarak geliştirilmiş bir komut satırı (CLI) hava durumu uygulamasıdır. Kullanıcının girdiği şehir için anlık sıcaklık, hissedilen sıcaklık ve hava durumu açıklamasını getirir.

## 🚀 Özellikler

* **API Entegrasyonu:** `requests` kütüphanesi ile canlı veri çekme.
* **Güvenlik:** API anahtarı `.env` dosyası üzerinden güvenli bir şekilde yönetilir.
* **Hata Yönetimi:** Geçersiz şehir isimleri veya bağlantı hataları için `try-except` blokları ile kullanıcı dostu uyarılar.

## 🛠️ Kurulum

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin.

### 1. Gereksinimleri Yükleyin
Proje dizininde terminali açın ve gerekli kütüphaneleri yükleyin:w

```bash
pip install requests python-dotenv


Proje ana dizininde .env adında bir dosya oluşturun.
OPENWEATHER_API_KEY=senin_api_anahtarin_buraya

