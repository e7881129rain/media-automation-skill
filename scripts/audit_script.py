#!/usr/bin/env python3
import sys
import re
from pathlib import Path

BANNED_PHRASES = [
    "總而言之", "換句話說", "眾所周知", "不可否認", "毫無疑問",
    "綜上所述", "在這個快節奏的時代", "隨著科技的發展"
]
MAX_SENTENCE_LEN = 60

def audit_file(filepath: str) -> int:
    path = Path(filepath)
    if not path.exists():
        print(f"[ERROR] 找不到腳本檔案: {filepath}")
        return 1

    content = path.read_text(encoding="utf-8")
    lines = content.splitlines()
    errors = []

    for idx, line in enumerate(lines, start=1):
        clean_line = line.strip()
        if not clean_line or clean_line.startswith("#") or clean_line.startswith(">"):
            continue

        # 檢查 AI 套話
        for phrase in BANNED_PHRASES:
            if phrase in clean_line:
                errors.append(f"Line {idx}: 發現冗餘 AI 套話 「{phrase}」 -> {clean_line}")

        # 依標點切分句子檢查長度
        sentences = re.split(r"[。！？!?]", clean_line)
        for s in sentences:
            s_clean = s.strip()
            if len(s_clean) > MAX_SENTENCE_LEN:
                errors.append(
                    f"Line {idx}: 單句過長 ({len(s_clean)} 字 > {MAX_SENTENCE_LEN} 字) -> {s_clean[:30]}..."
                )

    if errors:
        print("❌ 腳本審核未通過，請修正以下問題：")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("✅ 腳本審核通過：無超長句與冗餘套話。")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 audit_script.py <script.md>")
        sys.exit(1)
    sys.exit(audit_file(sys.argv[1]))
