# 📌 Phase 3 & 4: 本地 AI 語音聽打、無損粗剪與 NLE 連動

## 自主性等級：Low Autonomy (涉及影音剪輯，強制 Human-in-the-Loop)

## 執行規範
1. **安全備份 (`MUST`)**：
   * 開始前 `MUST` 確認 `拍帶/` 內原始毛片已完整備份或唯讀鎖定。
2. **抽音與本地辨識 (`MUST`)**：
   * 調用 `FFmpeg` 抽取 `16kHz` 單聲道 WAV 音軌。
   * 調用 `Faster-Whisper`（CPU 環境強制 `compute_type="int8"`）搭配 `OpenCC (s2twp)` 輸出帶精準時間軸之繁體中文逐字稿。
   * 套用專案內 `專有名詞表.json`（如 `Antigravity`、`MacBook`、`GPT`）進行自動正字。
3. **NG 片段偵測與人類確認斷點 (`MUST PAUSE`)**：
   * 自動標記「重來」、「這段剪掉」等口誤指令，以及音量低於閾值之無效片段。
   * **Human-in-the-Loop Gate**：`MUST` 輸出《擬刪除 NG 片段時間軸清單》並**完全暫停**，等待使用者確認或調整後，方可進行下一步。
4. **停頓切除與 NLE 無損匯出 (`MUST`)**：
   * 將超過 `0.8 秒` 的無聲停頓裁切，保留 `0.25 秒` 自然呼吸氣口。
   * **Premiere Pro / DaVinci Resolve**：生成標準 `.fcp7xml` 時間軸檔（直接映射原始高清毛片路徑，實現無損剪輯）。
   * **剪映 (CapCut)**：匯出預覽用 `MP4` 粗剪檔與時間軸對齊之 `.srt` 字幕檔。

## Phase 3-4 終止條件 (Exit Criteria)
- 已產出 `.fcp7xml` 或預覽 `MP4` + 對齊 `.srt`，且所有剪輯點位皆經過使用者確認。
