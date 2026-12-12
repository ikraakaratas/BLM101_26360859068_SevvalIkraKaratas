# BLM101_26360859068_SevvalIkraKaratas 
# BLM101 - Mini CPU Akümülatör Simülatörü

## Öğrenci Bilgileri

- **Ad Soyad:** Şevval İkra Karataş
- **Öğrenci No:** 26360859068
- **Ders:** BLM101
- **Grup:** 4. Grup (Son hane: 3 ve 8)

## Proje Konusu

**Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü**

Bu proje, basit bir işlemcinin komutları nasıl çalıştırdığını Python ile simüle eder. Program kullanıcıdan komutları alır, hafızada tutar ve her komutu **Fetch (Getir) -> Decode (Çöz) -> Execute (Yürüt)** makine döngüsüyle adım adım çalıştırır. Her adımın sonunda **PC (Program Counter)** ve **Akümülatör** değeri ekrana yazdırılır.

**Kitap referansı:** Chapter 2 (2.1 Computer Architecture, 2.3 Program Execution: Fetch, Decode, Execute)

## Temel Kavramlar

### CPU Yazmaçları (Registers)

| Yazmaç | Koddaki karşılığı | Görevi |
|--------|-------------------|--------|
| **PC** (Program Counter) | `pc` | Sıradaki komutun hafızadaki adresini tutar |
| **IR** (Instruction Register) | `ir` | O anda işlenen komutu tutar |
| **ACC** (Accumulator) | `acc` | İşlemlerin sonucunun tutulduğu tek yazmaç |

### Makine Döngüsü

- **Fetch:** PC'nin gösterdiği komut hafızadan alınıp IR'ye yazılır.
- **Decode:** Komut, işlem kodu (opcode) ve sayı (operand) olarak ayrılır.
- **Execute:** İşlem yapılır ve akümülatör güncellenir. Ardından PC bir artırılır.

### Akümülatör Tabanlı Mimari

Bu mimaride tek bir veri yazmacı (ACC) bulunur. Tüm işlemler bu yazmaçtaki değer üzerinde yapılır ve sonuç yine ACC'ye yazılır. Örneğin `ADD 5` komutu, ACC'deki değere 5 ekler ve sonucu ACC'ye koyar. Bu yüzden komutların yalnızca tek bir operandı vardır.

## Desteklenen Komutlar

| Komut | Açıklama | Örnek |
|-------|----------|-------|
| `LOAD X` | Akümülatörün eski değerini siler, yerine `X` yazar | `LOAD 10` |
| `ADD X` | Akümülatöre `X` ekler | `ADD 5` |
| `SUB X` | Akümülatörden `X` çıkarır | `SUB 3` |
| `MUL X` | Akümülatördeki sayıyı `X` ile çarpar | `MUL 2` |
| `HALT` | Programı durdurur | `HALT` |

Komutlar küçük harfle girilse de program bunları otomatik olarak büyük harfe çevirir.

## Kurulum ve Çalıştırma

1. Bilgisayarınızda **Python 3** kurulu olmalıdır. Ek bir kütüphane gerekmez.
2. Repoyu indirin:
   ```bash
   git clone https://github.com/<kullanici-adi>/BLM101_26360859068_SevvalIkraKaratas.git
   cd BLM101_26360859068_SevvalIkraKaratas
   ```
3. Programı çalıştırın:
   ```bash
   python src/projealistirma.py
   ```
4. Komutları tek tek girin. Girişi bitirmek için boş bir satırda **Enter**'a basın.

## Örnek Çalışma

Girdi:
```
Komut gir (bitirmek için boş bırak): LOAD 10
Komut gir (bitirmek için boş bırak): ADD 5
Komut gir (bitirmek için boş bırak): SUB 3
Komut gir (bitirmek için boş bırak): HALT
Komut gir (bitirmek için boş bırak):
```

Çıktı:
```
PC: 0 | Akümülatör: 10
PC: 1 | Akümülatör: 15
PC: 2 | Akümülatör: 12
PC: 3 | Akümülatör: 12
```

## Algoritma Açıklaması

Program iki ana fonksiyondan oluşur.

### 1. `program_oku()`

- Kullanıcıdan komutları `input()` ile satır satır alır.
- Girilen her komutu `.upper()` ile büyük harfe çevirir, böylece küçük harfle yazılan komutlar da tanınır.
- Kullanıcı boş satır girince `break` çalışır ve `while` döngüsü biter.
- Komutların tutulduğu listeyi (`hafiza`) döndürür.

### 2. `calistir(hafiza)`

Başlangıçta `pc = 0`, `acc = 0` ve `calisiyor = True` olarak ayarlanır. `calisiyor` değişkeni bir bayrak görevi görür: `HALT` komutu gelince `False` olur ve döngü durur.

`while calisiyor and pc < len(hafiza)` koşulu doğru olduğu sürece her turda şunlar yapılır:

1. **FETCH:** `ir = hafiza[pc]` ile PC'nin gösterdiği komut IR'ye alınır.
2. **DECODE:** `ir.split()` ile komut parçalanır. İlk parça işlem kodu (`islem`), ikinci parça sayıdır (operand).
3. **EXECUTE:** `islem` değerine göre `LOAD`, `ADD`, `SUB`, `MUL` veya `HALT` çalıştırılır ve akümülatör güncellenir.
4. Durum raporu `PC: x | Akümülatör: y` biçiminde yazdırılır.
5. `pc += 1` ile sıradaki komuta geçilir.

### Akış Özeti

```
Komutları oku -> PC=0, ACC=0 -> [FETCH -> DECODE -> EXECUTE -> yazdır -> PC+1] -> HALT veya komutlar bitince dur
```

## Dosya Yapısı

```
BLM101_26360859068_SevvalIkraKaratas/
├── src/
│   └── projealistirma.py
├── sunum.pdf
└── README.md
```
