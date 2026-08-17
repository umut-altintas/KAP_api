# KAP (Kamuyu Aydinlatma Platformu) API Python Client

Bu proje, **Merkezi Kayıt Kuruluşu (KAP)** tarafından sağlanan API servislerine Python üzerinden erişim sağlamak amacıyla geliştirilmiş basit bir API istemcisidir.

Proje; bildirimleri sorgulama, bildirim detaylarına erişme, ek dosyaları indirme, üye bilgilerini alma ve son bildirim indeksini öğrenme gibi temel KAP API işlemlerini kolaylaştırır.

## Özellikler

* KAP API'ye HTTP Basic Authentication ile bağlanma
* `.env` dosyasından API kimlik bilgilerinin okunması
* KAP üye listesini alma
* Bildirimleri sorgulama
* Bildirim detaylarını alma
* Bildirim ek dosyalarını indirme
* Son bildirim indeksini sorgulama
* API cevaplarını JSON olarak dışa aktarma
* İndirilen dosyaları otomatik olarak `data/` klasöründe saklama

---

## Gereksinimler

Projeyi çalıştırmak için:
- `.env` dosyası içine apiportal üzerinden aldığınız `api key` ve `api secret key` bilgilerini giriş yapmalısınız. 

---

# API Endpoint'leri

Projede kullanılan temel endpoint'ler aşağıdaki gibidir:

| Endpoint               | Açıklama                              |
| ---------------------- | ------------------------------------- |
| `/members`             | KAP üye bilgilerini getirir           |
| `/disclosures`         | Bildirimleri sorgular                 |
| `/disclosureDetail`    | Bildirim detaylarını getirir          |
| `/downloadAttachment`  | Bildirim ek dosyalarını indirir       |
| `/lastDisclosureIndex` | Son bildirim indeksini getirir        |
| `/funds`               | Fon bilgilerini getirir               |
| `/fundDetail`          | Fon detaylarını getirir               |
| `/memberSecurities`    | Üye menkul kıymet bilgilerini getirir |
| `/blockedDisclosures`  | Engellenmiş bildirimleri getirir      |
| `/caEventStatus`       | Kurumsal aksiyon durumlarını getirir  |

Mevcut Python sınıfında aktif olarak kullanılan servisler arasında özellikle `members`, `disclosures`, `disclosureDetail`, `downloadAttachment` ve `lastDisclosureIndex` bulunmaktadır.

---

# Dikkat

* Bu proje, KAP API servisleri üzerinde çalışmak için hazırlanmış basit bir Python istemcisidir.
* KAP ile veri yayın sözleşmesi imzalanmadıkça güncel verilere ulaşmak mümkün değildir. Buradan alacağınız veriler Ocak 2023 - Aralık 2023 ile sınırlıdır.
* KAP api'nin bireysel sözleşmesi bulunmamakta olup kurumsal olmadıkça güncel verilere erişmek mümkün değildir.

---

# Lisans

Bu proje eğitim, araştırma ve kişisel yazılım geliştirme amacıyla hazırlanmıştır.
