#!/usr/bin/env python3
import sys
import re
from pathlib import Path

MAX_LINE_CHARS = 16

def clean_subtitle_text(text: str) -> str:
    # 去除逗號、句號、頓號，保留問號、驚嘆號與單引號
    text = re.sub(r"[，。、,;]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    if len(text) <= MAX_LINE_CHARS:
        return text

    # 保護英文單字/專有名詞不被從中切斷
    tokens = re.findall(r"[A-Za-z0-9_.-]+|[一-鿿]|[^\w\s]", text)
    lines = []
    current_line = ""

    for token in tokens:
        sep = " " if (current_line and re.match(r"^[A-Za-z0-9]", token) and re.match(r".*[A-Za-z0-9]$", current_line)) else ""
        if len(current_line) + len(sep) + len(token) <= MAX_LINE_CHARS:
            current_line += sep + token
        else:
            if current_line:
                lines.append(current_line.strip())
            current_line = token

    if current_line:
        lines.append(current_line.strip())

    return "\n".join(lines)

def process_srt(input_path: str, output_path: str) -> int:
    in_file = Path(input_path)
    if not in_file.exists():
        print(f"[ERROR] 找不到輸入 SRT 檔案: {input_path}")
        return 1

    content = in_file.read_text(encoding="utf-8")
    blocks = re.split(r"
\s*
", content.strip())
    output_blocks = []

    for block in blocks:
        lines = block.splitlines()
        if len(lines) >= 3:
            idx = lines[0]
            timestamp = lines[1]
            raw_text = " ".join(lines[2:])
            formatted_text = clean_subtitle_text(raw_text)
            output_blocks.append(f"{idx}\n{timestamp}\n{formatted_text}")
        else:
            output_blocks.append(block)

    Path(output_path).write_text("\n\n".join(output_blocks) + "\n", encoding="utf-8")
    print(f"✅ 字幕格式化完成: {output_path}")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 format_srt.py <input.srt> <output.srt>")
        sys.exit(1)
    sys.exit(process_srt(sys.argv[1], sys.argv[2]))
