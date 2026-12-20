# Ön kayıt v2: Bölüm 35 eşleştirilmiş yeniden koşu

v1 (onkayit.md, SHA-256 6a2bfdd2…, 01:30 UTC) dört koşudan sonra durduruldu:
yanıtların %23–53'ü katı JSON olarak ayrıştırılamadı, çünkü model tutarı
tırnaksız ve Türkçe biçimle yazdı (`"amount": 482,50`). Bu bir ölçüm düzeneği
hatası; v1 verisi analizde kullanılmaz, raporda anılır. v2 yalnız iki şeyi
değiştirir, gerisi v1 ile aynıdır (model, süit, seed'ler, koşu planı, karar
kuralları, analiz):

1. Biçim kuralına "bütün değerler çift tırnak içinde metin olsun" eklendi.
   Bu cümle A, B ve C'nin üçünde de aynı; B'de silinen yine yalnız city kuralı,
   C yine aynı altı kuralın ters sırası.
2. Ayrıştırıcı: önce katı JSON; olmazsa satır satır `"anahtar": değer` yedeği.
   Katı JSON'un başarısız olduğu yanıt oranı ayrıca raporlanır.

## Karar kuralları (v1 ile aynı, koşudan önce sabit)
1. Toplam kuralı: taban = A taban koşularının (t1–t5) alan doğruluğu ortalaması;
   aday koşu tabanın 1,0 puandan fazla altındaysa engellenir.
2. Kritik alan kuralı: aday koşuda bir alanın doğru sayısı (100 üzerinden),
   tabanın o alandaki ortalamasından 5'ten fazla düşükse kritik alan hatası
   işaretlenir ve koşu engellenir.
3. Sürüm kararı: beş koşudan en az üçü engellenirse sürüm durdurulur.
4. Yanlış alarm = A yeni koşularından (a1–a5) engellenen; kaçırma = B ve C
   koşularından engellenmeyen.

## Eşleştirilmiş analiz (v1 ile aynı)
- Madde başına beş koşudaki tam eşleşme oranı; fark üzerinden kesin işaret testi.
- Alan doğruluğu farkı için madde düzeyinde bootstrap, 10.000 çekiliş, seed 35, %95.
- t1 ile adayın 1. koşusu arasında McNemar (kesin), tam eşleşme üzerinde.
- Betimleyici: yanlış day değerlerinden kaçı tutarın baştaki rakamları.
