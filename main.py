import os

ENTRY = "0-2 06:00 alarm+receipt '+105/-27/net+78'; VO 'AI worked all night — read the receipt.' C:1wd/.3s Anton74 4px 64%Y;+=grn,-=red,NET=yel. 2-7 02:00 LP+30;7-12 RH1 03:30 claim+40;12-16 RH2 05:00 swap+35;16-24 RH3 fee-27;24-30 receipt, NET78->0s. Pika2.2/Kokoro1.1x/WhisperX/CapCut"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)} (gate 1-280)")


if __name__ == "__main__":
    main()
