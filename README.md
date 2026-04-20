# Güneş Sistemi ve Artemis II Görselleştirme Projesi

Bu proje, Python kullanılarak hazırlanmış basit bir uzay görselleştirme uygulamasıdır. Menü tabanlı olarak çalışır ve iki farklı simülasyon sunar:

- Güneş, Merkür, Venüs, Dünya ve Mars'ın basitleştirilmiş anlık konumlarını görselleştirme
- Artemis II görevinin Ay çevresindeki serbest dönüş rotasını animasyon olarak gösterme

Amaç; temel astronomi kavramlarını, yörünge mantığını ve `matplotlib` ile görsel üretimini sade bir örnek üzerinden göstermektir.

## Uygulama Ne İşe Yarıyor?

Uygulama eğitim ve deneme amaçlıdır. Gerçek zamanlı, bilimsel hassasiyeti yüksek bir uzay simülasyonu yerine, anlaşılır ve görsel olarak takip edilebilir bir model sunar.

Şunlar için kullanılabilir:
- Python ile grafik çizimi öğrenmek
- Basit astronomi ve yörünge mantığını görmek
- `matplotlib` animasyon yapısını incelemek
- Küçük ölçekli bir görsel simülasyon projesi üzerinde geliştirme yapmak

## Artemis II Yörünge Mantığı (Sekiz Şekli)

Simülasyonda görülen ve "8" rakamına benzeyen rota, Artemis II'nin güvenli dönüş stratejisini (Free Return Trajectory) temsil eder:

- **Serbest Dönüş:** Araç, Ay'ın kütleçekimini bir sapan gibi kullanarak, motor arızası gibi acil durumlarda ekstra yakıt harcamadan Dünya'ya geri dönecek şekilde planlanmıştır.
- **Göreli Hareket:** Dünya merkezli bir bakış açısıyla; araç Dünya'dan saat yönünün tersine çıkar, Ay'ın arkasından dolanırken onun çekimiyle yön değiştirir ve bu sefer saat yönünde bir kavis çizer. Bu iki farklı dönüş yönü, görselde karakteristik bir "8" izi oluşturur.



## Nasıl Çalışıyor?

Program açıldığında terminalde bir menü gösterilir:

- `1` seçilirse: J2000 başlangıç zamanına göre geçen gün sayısı hesaplanır ve bazı gezegenlerin yaklaşık açısal konumları bulunarak yörüngeleriyle birlikte çizilir.
- `2` seçilirse: Dünya-Ay sistemi için hazırlanmış basitleştirilmiş bir rota üzerinden Artemis II görevi animasyonlu şekilde gösterilir.
- `Q` seçilirse: Program kapanır.

## 🤖 Proje Geliştirme Notu

Bu projedeki tüm kod yapısı, teknik açıklamalar ve simülasyon mantığı, **kullanıcının vizyonu ve yönlendirmeleri doğrultusunda bir yapay zeka aracı tarafından geliştirilmiştir.** Projenin fikir babası ve yöneticisi kullanıcıdır; yapay zeka ise bu fikirleri çalışan bir Python uygulamasına ve dökümantasyona dönüştürmüştür.

## Gereksinimler

Projeyi çalıştırmak için aşağıdaki Python paketleri gerekir:
- `numpy`
- `matplotlib`

## Kurulum

Önce Python 3 kurulu olduğundan emin olun. Ardından gerekli paketleri yükleyin:

```bash
pip install numpy matplotlib