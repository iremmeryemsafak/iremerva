# iremerva
# iremerva
# Akıllı Tarım Yönetim Sistemi (NYP Projesi)

Bu proje, Nesne Yönelimli Programlama (NYP) dersi kapsamında iki kişi ortak geliştirdiğimiz hasat, depolama ve satış sistemi. Kendi modüllerimizi ayrı dosyalarda kurduk, iki modülün birbirine bağlanıp çalışmasını da ortak `main.py` içinde toparladık.

## Modüller Kimde ve Neler Yapıyor?

* **Depo Modülü (`app/modules/module_3/`) — İrem:**
  * `base.py`: `BaseClass3` soyut ana sınıfı. Ortak alanları (`hasat_id`, `parsel_id`, `urun_adi`, `miktar_kg`, `kalite`, `durum`, `depo_konumu`, `gun_sayisi`, `aciklama`), hatalı veri girmeyi engelleyen `@property` / `setter` kontrollerini ve her deponun kendi değerini hesaplaması için `depo_degeri_hesapla` soyut metodunu tutuyor.

  * `implementations.py`: `SiloStorage`, `ColdStorage` ve `DryStorage` sınıfları. Her depo tipine göre kapasite, sıcaklık, nem/havalandırma ve net değer hesabı burada.

  * `repository.py`: `HarvestRepository` sınıfı. Kayıt ekleme-silme, arama/filtreleme, toplam miktar/değer hesabı ve ID ile miktar/durum güncelleme işlerini yapıyor.

  * `demo.py`: Depo tarafını tek başına çalıştırıp denemek için örnek senaryo.



* **Satış Modülü (`app/modules/module_4/`) — Erva:**
  * `base.py`: `SatisTemeli` soyut ana sınıfı. Satış bilgilerini (`satis_id`, `hasat_id`, `alici_adi`, `miktar_kg`, `birim_fiyat`, `satis_tarihi`, `durum`), durum geçişlerini (`offered`, `confirmed`, `delivered`, `cancelled`) ve `toplam_tutar_hesapla` / `ozet_bilgi` soyut metodlarını içeriyor.

  * `implementations.py`: `ToptanSatis`, `PerakendeSatis` ve `SozlesmeliSatis` sınıfları. İndirim, tezgah ücreti veya sözleşme fiyatı gibi satış türüne özel hesapları burada yapıyor.

  * `repository.py`: `SatisDeposu` sınıfı. Satış teklifi açma, alıcı veya tarihe göre filtreleme, onay/teslim/iptal işlemleri ve gelir raporlarını yönetiyor.

  * `demo.py`: Satış tarafını tek başına çalıştırıp denemek için örnek senaryo.



## İki Modülü `main.py` İçinde Nasıl Bağladık?

Kendi modüllerimizdeki kuralları ve yazdığımız birim testleri bozmadan, iki modülü ortak akışta `main.py` (`run_demo()`) üzerinden birbirine bağladık:

* **`hasat_id` dönüşümü:** Depo tarafında `hasat_id` sayı (`int`, örneğin `1`), satış tarafında ise metin (`str`, örneğin `"HAS-1"`) istendiği için arada çeviri yaptık.

* **Stok ve uygunluk kontrolü:** Satış oluşturmadan önce depoda o kayıt var mı, `satisa_hazir_mi()` ile satışa uygun mu ve yeterli kilo var mı kontrol ettik.

* **Teslimattan sonra depoyu güncelleme:** Satış teslim edilince depodaki miktardan düşülen kiloyu çıkardık; `SiloStorage` ise doluluk oranını yeniden hesapladık ve ürün tamamen biterse durumunu `"sold"` yaptık.

## Projeyi Nasıl Çalıştırırız?

Proje ana klasöründeyken terminalde şu komutlarla çalıştırabilirsin:

python main.py
python -m unittest discover -s tests -vs