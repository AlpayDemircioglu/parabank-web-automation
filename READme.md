# 🧪 ParaBank Web Test Automation (Selenium + Pytest)

Bu projede **ParaBank demo web sitesi** üzerinde  
✅ **Başarılı Register (Kayıt Olma)**  
✅ **Başarılı Login (Giriş Yapma)**  
senaryoları **Selenium + Pytest** kullanılarak otomatikleştirilmiştir.

Proje **Page Object Model (POM)** mimarisi kullanılarak geliştirilmiştir.

---

## 🚀 Kullanılan Teknolojiler

- Python 3.10
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- ChromeDriver
- WebDriverWait (Explicit Wait)
---
## 🧱 Page Object Model (POM) Yapısı

- **Locatorlar** Page class içinde tanımlanmıştır
- **Test dataları** (kullanıcı adı, şifre vb.) sabit olarak Page içinde tutulmuştur
- Test dosyası sadece **iş akışını** çağırır

Bu sayede:
- Kod okunabilirliği artar
- Bakımı kolaydır
- Tekrar kullanılabilir yapı sağlanır

---

## ✅ Test Senaryoları

### 🔹 1. Başarılı Register Testi
- Ana sayfaya gidilir
- Register butonuna tıklanır
- Tüm zorunlu alanlar doğru bilgilerle doldurulur
- Kayıt işlemi tamamlanır

### 🔹 2. Başarılı Login Testi
- Login sayfasına gidilir
- Geçerli kullanıcı adı ve şifre girilir
- Login işlemi gerçekleştirilir

---

## 👤 Geliştirici
Alpay Demircioğlu
Junior Software QA Tester
🔗 GitHub: https://github.com/AlpayDemircioglu