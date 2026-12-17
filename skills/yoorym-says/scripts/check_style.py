"""AI 말투 기계 검사. 사용법: python check_style.py answer.txt

같은 폴더의 banned.txt와, 있으면 ~/.claude/jasoseo-data/banned.txt(개인 목록)를 쓴다.
"""
import re
import sys
from pathlib import Path

RULE_FILES = [
    Path(__file__).with_name("banned.txt"),
    Path.home() / ".claude" / "jasoseo-data" / "banned.txt",
]


def load_rules(paths):
    rules = []
    for path in paths:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            # 정규식 안에도 |가 있으므로 첫 칸과 마지막 칸만 떼어낸다
            limit, rest = line.split("|", 1)
            pattern, hint = rest.rsplit("|", 1)
            rules.append((int(limit), pattern, hint))
    return rules


def check(text, rules):
    found = []
    for limit, pattern, hint in rules:
        hits = [m.group() for m in re.finditer(pattern, text)]
        if len(hits) > limit:
            found.append(f"'{hits[0]}' {len(hits)}회 (허용 {limit}회): {hint}")
    for sentence in re.split(r"(?<=[.?!])\s+|\n", text):
        if sentence.count(",") >= 3:
            found.append(f"쉼표 {sentence.count(',')}개인 문장: {sentence.strip()[:40]}…")
    return found


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    text = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    result = check(text, load_rules(RULE_FILES))
    print("\n".join(result) if result else "걸린 항목 없음")
