import argparse
from secrets import choice
import string
import sys
import time

def generate_to_file(count: int, length: int, outfile: str, show_progress: bool = True):
    charset = string.ascii_letters + string.digits
    start = time.time()

    with open(outfile, 'w', encoding = 'utf-8') as f:
        for i in range(1, count + 1):
            pwd = "".join(choice(charset) for _ in range(length))
            f.write(pwd + '\n')
            if (show_progress and (i % 10000 == 0 or i == count)):
                elapsed = time.time() - start
                rate = i / elapsed if elapsed > 0 else 0
                print(f"[{i}/{count}] ~{rate:.0f} pwd/s elapsed: {elapsed:.1f}s", flush=True)

def parse_args():
    p = argparse.ArgumentParser(description="Fast wordlist generator (letters+digits, mixed case).")
    p.add_argument("-c", "--count", type=int, required=True, help="Kaç parola üretilecek (ör. 100000)")
    p.add_argument("-l", "--length", type=int, required=True, help="Her parolanın uzunluğu (ör. 12)")
    p.add_argument("-o", "--outfile", type=str, default="wordlist.txt", help="Çıktı dosyası")
    p.add_argument("--no-progress", action="store_true", help="İlerleme bilgisini gösterme")
    return p.parse_args()

if __name__ == '__main__':
    args = parse_args()
    if args.count <= 0 or args.length <= 0:
        print("count ve length pozitif olmalı.", file=sys.stderr)
        sys.exit(2)
    
    print(f"Üretim: {args.count} adet, {args.length} karakter, dosya: {args.outfile}")
    generate_to_file(args.count, args.length, args.outfile, show_progress=not args.no_progress)
    print("Tamamlandı.")