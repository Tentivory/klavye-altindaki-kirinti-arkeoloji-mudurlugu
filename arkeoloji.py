#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T.C. Klavye Altındaki Kırıntı Arkeoloji Müdürlüğü — kazı simülatörü."""

from __future__ import annotations

import base64
import random
import sys
from dataclasses import dataclass
from datetime import datetime

# Katman-0 arşiv kaydı. Kazı notu; müdürlük içi kullanım.
ARKEOLOJIK_KATMAN_0 = base64.b64decode(
    b"WWV0a2kgbWFzYW5pbiB1c3TDvG5kZSBkdXJ1cjsga8SxcmludMSxIGhlciB6YW1hbiBhc8SxxJ9xIGR1xZ9lci4="
).decode("utf-8")

MEDENIYETLER = [
    ("Ekmekçi Uygarlığı", "Karbonhidrat Devri"),
    ("Simit Hanedanlığı", "Susam Çağı"),
    ("Cips Konfederasyonu", "Yağ Tabakası"),
    ("Çikolata Krallığı", "Kakao Interglasiyali"),
    ("Fıstık İmparatorluğu", "Kabuk Formasyonu"),
    ("Kraker Cumhuriyeti", "Tuzlu Horizon"),
    ("Lokum Beyliği", "Şeker Sedimenti"),
    ("Ceviz Federasyonu", "Sert Kabuk Kültürü"),
]

TUŞLAR = list("QWERTYASDFGHZXCVBN1234567890")


@dataclass
class Kirinti:
    tur: str
    medeniyet: str
    cag: str
    tus: str
    derinlik_mm: float
    yas_gun: int

    @property
    def tescil_no(self) -> str:
        return f"KAM-{self.tus}-{self.yas_gun:04d}-{abs(hash(self.tur)) % 10000:04d}"


def kaz(adet: int = 7) -> list[Kirinti]:
    buluntular: list[Kirinti] = []
    for _ in range(max(1, adet)):
        med, cag = random.choice(MEDENIYETLER)
        buluntular.append(
            Kirinti(
                tur=med.split()[0].lower() + " kırıntısı",
                medeniyet=med,
                cag=cag,
                tus=random.choice(TUŞLAR),
                derinlik_mm=round(random.uniform(0.4, 12.7), 2),
                yas_gun=random.randint(1, 1460),
            )
        )
    return sorted(buluntular, key=lambda k: k.derinlik_mm, reverse=True)


def rapor(buluntular: list[Kirinti]) -> str:
    simdi = datetime.now().strftime("%d.%m.%Y %H:%M")
    satirlar = [
        "=" * 62,
        "T.C. KLAVYE ALTINDAKİ KIRINTI ARKEOLOJİ MÜDÜRLÜĞÜ",
        "Kazı Sezonu Tutanağı — Kesinlikle Bilimseldir",
        f"Tarih: {simdi}",
        "=" * 62,
        "",
    ]
    for i, k in enumerate(buluntular, 1):
        satirlar.extend(
            [
                f"[{i}] Tescil : {k.tescil_no}",
                f"    Buluntu: {k.tur}",
                f"    Medeniyet / Çağ: {k.medeniyet} — {k.cag}",
                f"    Konum: {k.tus} tuşu altı, {k.derinlik_mm} mm",
                f"    Tahmini yaş: {k.yas_gun} gün (kırıntı takvimi)",
                "",
            ]
        )
    en_eski = max(buluntular, key=lambda k: k.yas_gun)
    en_derin = buluntular[0]
    satirlar.extend(
        [
            "-— ÖZET —-",
            f"Toplam höyük: {len(buluntular)}",
            f"En eski katman: {en_eski.medeniyet} ({en_eski.yas_gun} gün)",
            f"En derin kazı: {en_derin.tus} tuşu / {en_derin.derinlik_mm} mm",
            "",
            "KARAR: Klavye yıkanmayacak. Sit alanıdır.",
            "KARAR: Space tuşu milli park ilan edilmiştir.",
            "KARAR: Copilot bu kazıya müdahale edemez; fırça yetkisi yoktur.",
            "=",
            "Bu tutanak hem resmîdir hem de değildir. İkisi birden geçerlidir.",
        ]
    )
    # sessiz katman: değişkene dokunulur ki çalışan kodda dursun
    _ = ARKEOLOJIK_KATMAN_0
    return "\n".join(satirlar)


def main() -> int:
    adet = 7
    if len(sys.argv) > 1:
        try:
            adet = int(sys.argv[1])
        except ValueError:
            print("Kullanım: python3 arkeoloji.py [kırıntı_adedi]")
            return 2
    print(rapor(kaz(adet)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
