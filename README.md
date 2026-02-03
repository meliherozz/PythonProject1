# PythonProject1  
## Görüntü İşleme ile Türk Lirası (10 TL – 100 TL) Tanıma Projesi

Bu proje, **görüntü işleme ve derin öğrenme** yöntemleri kullanılarak
Türk Lirası banknotlarının tanınmasını ve sınıflandırılmasını amaçlamaktadır.
Proje kapsamında yalnızca para tespiti değil, aynı zamanda **banknotun 10 TL mi yoksa 100 TL mi olduğunun ayırt edilmesi** hedeflenmiştir.

---

## 🎯 Projenin Amacı
- Kamera görüntülerinden Türk Lirası banknotlarını tespit etmek  
- Tespit edilen banknotun **değerini (10 TL / 100 TL)** doğru şekilde sınıflandırmak  
- Gerçek zamanlı veya görüntü tabanlı para tanıma sistemi geliştirmek  
- Derin öğrenme tabanlı nesne tanıma algoritmalarını uygulamalı olarak öğrenmek  

---

## 🧠 Kullanılan Yöntem ve Aşamalar

### 1️⃣ Veri Seti Oluşturma
- İlk aşamada **kamera kullanılarak** 10 TL ve 100 TL banknotlarına ait görüntüler elde edilmiştir.
- Farklı açılar, ışık koşulları ve mesafeler kullanılarak veri çeşitliliği artırılmıştır.
- Elde edilen görüntüler ham veri seti olarak hazırlanmıştır.

---

### 2️⃣ Veri Etiketleme (Roboflow)
- Toplanan görüntüler **Roboflow** platformuna yüklenmiştir.
- Banknotlar, sınıflarına göre **etiketlenmiştir**:
  - `10_TL`
  - `100_TL`
- Etiketleme işlemi bounding box (nesne tespiti) yöntemiyle yapılmıştır.

---

### 3️⃣ Veri Setinin Bölünmesi
Roboflow üzerinden veri seti otomatik olarak üç parçaya ayrılmıştır:
- **Train (Eğitim Verisi)**  
- **Validation (Doğrulama Verisi)**  
- **Test (Test Verisi)**  

Bu ayrım, modelin genelleme yeteneğini artırmak ve aşırı öğrenmeyi (overfitting) önlemek amacıyla yapılmıştır.

---

### 4️⃣ Model Eğitimi (YOLOv10 – Google Colab)
- Model eğitimi için **Google Colab** ortamı kullanılmıştır.
- Nesne tespiti algoritması olarak **YOLOv10** tercih edilmiştir.
- Eğitim süreci sonunda **ağırlıklı eğitim (trained weights)** elde edilmiştir.
- En iyi sonuç veren model çıktısı: best.pt dosyası olarak kaydedilmiştir.

---

### 5️⃣ Modelin PyCharm Ortamında Kullanılması
- Eğitilen **best.pt** dosyası PyCharm ortamına aktarılmıştır.
- Python ile geliştirilen uygulama sayesinde:
  - Görüntüde para olup olmadığı tespit edilmekte
  - Paranın **10 TL mi yoksa 100 TL mi olduğu** belirlenmektedir
- Sistem yalnızca para tanımakla kalmayıp **değer sınıflandırması** da yapmaktadır.

---

## ⚙️ Temel Özellikler
- Kamera veya görüntü üzerinden banknot tespiti  
- YOLOv10 tabanlı nesne tanıma  
- 10 TL ve 100 TL banknotlarını ayırt edebilme  
- Gerçek zamanlı veya statik görüntü analizi  
- Yüksek doğruluk oranı ile sınıflandırma  

---

## 🛠 Kullanılan Teknolojiler
- **Python**
- **YOLOv10**
- **OpenCV**
- **Roboflow**
- **Google Colab**
- **PyCharm**
- Derin öğrenme ve görüntü işleme kütüphaneleri

---

## 📂 Proje Yapısı
- `dataset/` : Eğitim, test ve doğrulama verileri  
- `best.pt` : Eğitilmiş YOLOv10 model ağırlıkları  
- `.py` dosyaları : Görüntü işleme ve tespit kodları  
- `README.md` : Proje açıklaması  

---

## 🚀 Çalıştırma
1. Projeyi klonlayın:
```bash
git clone https://github.com/meliherozz/PythonProject1.git

