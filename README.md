# gen_wordlist

**Klasör:** `python_scripts/gen_wordlist/`

Bu repository altında hızlı, bellek dostu ve CLI üzerinden çalıştırılabilen bir **wordlist üretici** Python scripti bulunur. Script; büyük/küçük harfler ve rakamlardan oluşan rastgele parolalar üretir ve çıktı dosyasına satır satır yazar — **aircrack-ng** gibi araçlarla doğrudan kullanılabilecek formatta.

## İçerik

```
python_scripts/
└── gen_wordlist/
    ├── gen_wordlist.py      # Ana script (CLI destekli)
    ├── LICENSE              # MIT lisansı
```

## Gereksinimler

* Python 3.8+ (3.10+ önerilir)
* Standart kütüphane (`secrets`, `string`, `argparse`, `time`) — ek paket gerekmez

## Kullanım

Terminalde script dosyasının bulunduğu klasöre gidip çalıştırabilirsiniz:

```bash
python3 gen_wordlist.py -c 100000 -l 12 -o wordlist.txt
```

Parametreler:

* `-c`, `--count`    : Üretilecek parola sayısı (zorunlu)
* `-l`, `--length`   : Her parolanın uzunluğu (zorunlu)
* `-o`, `--outfile`  : Çıktı dosyası adı (varsayılan: `wordlist.txt`)
* `--no-progress`    : İlerleme bilgisini göstermeyi kapatır
* `--step`           : İlerleme mesajını kaç kayıtta bir yazacağını ayarlar (varsayılan `10000`)
* `-h`, `--help`     : Yardım metnini gösterir

Örnekler:

```bash
# 100.000 adet, 12 karakter uzunluğunda parola üretip kaydet
python3 gen_wordlist.py -c 100000 -l 12 -o wordlist_100k_12.txt

# İlerleme göstermeden 1 milyon parola üret
python3 gen_wordlist.py -c 1000000 -l 10 -o biglist.txt --no-progress
```

## Aircrack-ng ile uyumluluk

* Üretilen dosya **her satıra bir parola** yazacak şekilde (`\n` newline) biçimindedir. Aircrack-ng ve benzeri araçlarla doğrudan kullanılabilir.


## Performans & İpuçları

* Script **bellek dostu** çalışır: parolalar bellekte biriktirilmez, direkt dosyaya yazılır — milyonlarca satır üretmek disk alanına bağlıdır.
* `secrets.choice` kriptografik olarak güçlü rastgelelik sağlar. Rastgele veriler sıkıştırılmayacağı için gzip ile büyük kazanç beklemeyin.
* Çok yüksek üretimlerde disk I/O sınırlayıcı olabilir.


## Katkı ve Lisans

* Lisans: **MIT** 


