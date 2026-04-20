# Güneş Sistemi Görselleştirme Projesi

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

## Nasıl Çalışıyor?

Program açıldığında terminalde bir menü gösterilir.

- `1` seçilirse: J2000 başlangıç zamanına göre geçen gün sayısı hesaplanır ve bazı gezegenlerin yaklaşık açısal konumları bulunarak yörüngeleriyle birlikte çizilir.
- `2` seçilirse: Dünya-Ay sistemi için hazırlanmış basitleştirilmiş bir rota üzerinden Artemis II görevi animasyonlu şekilde gösterilir.
- `Q` seçilirse: program kapanır.

## Gereksinimler

Projeyi çalıştırmak için aşağıdaki Python paketleri gerekir:

- `numpy`
- `matplotlib`

## Kurulum

Önce Python 3 kurulu olduğundan emin olun. Ardından gerekli paketleri yükleyin:

```bash
pip install numpy matplotlib
```

## Çalıştırma

Proje klasöründe aşağıdaki komutu çalıştırın:

```bash
python main.py
```

Eğer sisteminizde `python` yerine `python3` kullanılıyorsa şu komutu çalıştırabilirsiniz:

```bash
python3 main.py
```

## Yapılan Basit İyileştirmeler

Kod üzerinde aşağıdaki küçük geliştirmeler uygulanmıştır:

- Program akışı `main()` yapısına taşındı
- `if __name__ == "__main__"` kullanılarak daha temiz bir giriş noktası oluşturuldu
- Geçersiz seçimlerde kullanıcıya tekrar giriş yapma imkanı verildi
- Menüye çıkış seçeneği eklendi
- Kod okunabilirliğini artırmak için sabitler ve yardımcı fonksiyonlar ayrıştırıldı
- Başlık ve eksen etiketleri biraz daha açıklayıcı hale getirildi

## Not

Bu proje yaklaşık hesaplamalar ve görsel anlatım için hazırlanmıştır. Astronomik veriler sadeleştirilmiştir; bu nedenle bilimsel analiz yerine eğitimsel gösterim amacıyla değerlendirilmelidir.
