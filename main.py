#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — make.fun one-liner entry.

Prediksi jujur tentang Bitcoin dan agen AI di 2027.
Writes exactly one line to /output/entry.txt (Python 3 stdlib only).

Pola pemenang yang dipakai: prediksi jujur + ambang yang bisa dicek
(BTC tutup di atas $150.000 pada 31 Des 2027) + peristiwa yang bisa dicek
(minimal 10 perusahaan agen-AI memegang BTC di treasury) + mekanisme
interaksi BTC x agen AI + tingkat keyakinan eksplisit (60%) + klausul
invalidasi. Tanpa hype, tanpa jaminan hasil.
Panjang teks: 175 karakter (batas 200).
"""

import os

LINE = "By 31 December 2027, Bitcoin closes above $150,000, and at least 10 AI-agent companies hold BTC in treasury — I'm 60% on both; wrong if agents still settle payroll in dollars."

OUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise SystemExit("line must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be exactly one line")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUT_PATH}")


if __name__ == "__main__":
    main()
