"""자기소개서 글자 수 세기. 사용법: python count_chars.py answer.txt"""
import sys


def count(text):
    text = text.replace("\r\n", "\n").strip()
    return {
        "공백 포함": len(text),
        "공백 제외": len("".join(text.split())),
        # 국내 채용 사이트의 바이트 기준: 한글 2, 영문 1
        "바이트(EUC-KR)": len(text.encode("cp949", errors="replace")),
        "바이트(UTF-8)": len(text.encode("utf-8")),
    }


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    with open(sys.argv[1], encoding="utf-8-sig") as f:
        for name, value in count(f.read()).items():
            print(f"{name}: {value}")
