KURS_NARXI = 3_500_000  # so'm

oquvchilar = [
    {"ism": "Ali", "ball": 90},
    {"ism": "Vali", "ball": 65},
    {"ism": "Hasan", "ball": 85},
]


def imtihon_tekshir(ball: int, o_tish_ball: int = 80) -> str:
    if ball >= o_tish_ball:
        return "Imtihondan o'tdi"
    return "Imtihondan o'ta olmadi"


def main():
    print(f"Avtomaktab kurs narxi: {KURS_NARXI:,} so'm\n")
    for oquvchi in oquvchilar:
        natija = imtihon_tekshir(oquvchi["ball"])
        print(f"{oquvchi['ism']}: {oquvchi['ball']} ball — {natija}")


if __name__ == "__main__":
    main()
