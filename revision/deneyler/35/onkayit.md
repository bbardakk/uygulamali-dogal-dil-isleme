# Ön kayıt: Bölüm 35 eşleştirilmiş yeniden koşu

Yazıldığı an: ilk model çağrısından önce (zaman damgası ve SHA-256 bu dosyanın
dışında, `onkayit.sha256` içinde tutulur). Bu dosya koşudan sonra değiştirilmez.

## Düzenek
- Model `qwen2.5:7b`, yerel ollama sunucusu 0.40.21, Apple M5 Max, sıcaklık 0,7,
  `num_predict` 160, istekler sırayla (paralellik 1).
- Süit: `suite.py` ile üretilen 100 mesaj (beş şablon × 20), seed 35.
  Alanlar: order_id, day, month, city, amount. Puanlama alan başına birebir metin
  eşleşmesi (`str(değer).strip()`); JSON ayrıştırılamazsa beş alan da yanlış.
- Ölçüler: alan doğruluğu = doğru alan / 500; tam eşleşme = beş alanı da doğru
  mesaj / 100. İkisi ayrı raporlanır.
- Sürümler: A (altı kural), B (city kuralı silinmiş), C (aynı altı kural ters sırada).
- Koşular: A taban koşuları t1–t5 (seed = 1000·r + madde sırası, r = 1..5);
  A yeni koşuları a1–a5 (aynı prompt, r = 6..10, A/A için);
  B ve C beşer koşu (r = 1..5). Sıra: her r için A, A-yeni, B, C blokları.

## Karar kuralları (koşudan önce sabitlendi)
1. **Toplam kuralı.** Taban = A taban koşularının (t1–t5) alan doğruluğu
   ortalaması. Bir aday koşu, tabanın **1,0 puandan fazla** altındaysa engellenir.
2. **Kritik alan kuralı.** Bir aday koşuda herhangi bir alanın doğru sayısı
   (100 üzerinden), taban koşularının o alandaki ortalamasından **5'ten fazla**
   düşükse "kritik alan hatası" işaretlenir ve koşu engellenir (toplam kuralı
   tetiklenmese bile).
3. **Sürüm kararı.** Bir sürümün beş koşusundan **en az üçü** engellenirse sürüm
   durdurulur.
4. Yanlış alarm = A yeni koşularından (a1–a5) engellenen sayısı.
   Kaçırma = B ve C koşularından engellenmeyen sayısı.

## Eşleştirilmiş analiz (koşudan önce sabitlendi)
- Birim madde (mesaj). Her madde için A tabanında ve adayda beş koşudaki tam
  eşleşme oranı; fark üzerinden kesin işaret testi (eşitlikler atılır, iki yönlü).
- Alan doğruluğu farkı için madde düzeyinde eşleştirilmiş bootstrap,
  10.000 çekiliş, seed 35, %95 yüzdelik aralık.
- Yalnız t1 ile adayın 1. koşusu için McNemar (kesin, iki yönlü), tam eşleşme
  üzerinde; örnek olarak.
- p değerine bakarak durdurma ya da kural değiştirme yok.

## Betimleyici ek
- Yanlış `day` değerlerinin kaçı, aynı mesajdaki tutarın baştaki rakamları?
  (Özgün bölümdeki hipotez; burada yalnız sayılır.)

## Pipeline denetimi
Ana koşudan önce, süitte olmayan üç mesajla (seed 99) yalnız ayrıştırmayı
denetleyen bir duman testi yapılır; sonuçları atılır ve rapora girmez.
