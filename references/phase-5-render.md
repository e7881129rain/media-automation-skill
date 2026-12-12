# 📌 Phase 5: 美術規範包渲染與 1080p 自動合成

## 自主性等級：Medium-Low Autonomy (批次算圖前需額度預警)

## 執行規範
1. **字幕格式確定性清洗 (`MUST`)**：
   * `MUST` 執行本地腳本格式化 `.srt` 字幕：
     ```bash
     python3 scripts/format_srt.py <input.srt> <output_clean.srt>
     ```
   * 強制規則：單行上限 16 字（不自動折行）、剔除句末逗號與句號（保留問號、驚嘆號、單引號）、英文專有名詞絕不斷詞。
2. **Edge Headless 透明字卡渲染 (`MUST`)**：
   * 讀取 `美術規範/` 內之 HTML/CSS 範本，代入當前章節標題與重點文字。
   * 調用 `Microsoft Edge --headless` 渲染為 `1920x1080` 透明底 PNG 字卡。
3. **FFmpeg 自動合成 (`MUST`)**：
   * 使用 `FFmpeg` 將粗剪影片、透明 PNG 字卡與清洗後 `.srt` 字幕壓製輸出 `1080p` 成品影片至 `成品輸出/`。
4. **高反差封面縮圖 (`MAY`)**：
   * 若使用者要求生成縮圖，先回報額度消耗，確認後調用繪圖模型生成無字高反差封面底圖。

## Phase 5 終止條件 (Exit Criteria)
- `成品輸出/` 已生成可正常播放之 1080p MP4 成品，且字幕排版符合 16 字與無句號規範。
