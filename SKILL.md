---
name: media-automation
description: >-
  執行自媒體影音製作自動化工作流（選題調研、防幻覺寫稿、Whisper 語音聽打粗剪、FCP7XML/SRT 匯出、
  Edge Headless 字卡渲染、YouTube CSV 數據復盤）。當使用者提供原始素材（拍帶/、素材/、歷史腳本/、
  YouTube CSV）並指定執行階段時觸發。不適用於一般純文字聊天或無明確輸入素材的發想。
version: 2.0.0
---

# 🎬 Media Automation Orchestrator (自媒體自動化主控規範)

## 📌 1. 觸發邊界與參數 (Trigger & Parameters)
* **適用情境**：處理明確的影音生產階段任務（`research` | `script` | `roughcut` | `render` | `analytics`）。
* **不適用情境**：無專案目錄結構之閒聊、單純翻譯、非自媒體軟體開發。
* **`MUST` 確認參數**：
  * `phase`: `[research | script | roughcut | render | analytics]`（若未指定，`MUST` 先詢問使用者欲執行之階段）。
  * `target_dir`: 專案根目錄路徑（預設為當前工作目錄 `./`）。

## ⚙️ 2. 本機工具鏈與硬體規範 (Environment Invariants)
執行本地腳本前，`MUST` 確保符合以下技術規範：
1. **Faster-Whisper 推論設定**：
   * CPU 環境（如無獨立顯卡 Mac/筆電）：`MUST` 設定 `device="cpu", compute_type="int8"`（`MUST NOT` 使用 `float16` 避免 CPU 核心崩潰）。
   * CUDA GPU 環境：`MAY` 設定 `device="cuda", compute_type="float16"`。
2. **依賴工具**：`FFmpeg`、`Python 3.10+`、`OpenCC`（簡轉台灣正體）、`Microsoft Edge (Headless)`。
3. **檔案格式邊界**：本地試算表統一讀寫 `.xlsx`；僅在明確具備 Google Workspace API/連接器時，方執行雲端同步。

## 🔄 3. 漸進式執行路由 (Progressive Disclosure Routing)
Agent `MUST NOT` 一次讀取所有 `references/` 檔案。`MUST` 僅根據 `phase` 參數加載對應之單一階段規範：

* `phase == "research"` ➔ 加載 `references/phase-1-research.md`
* `phase == "script"` ➔ 加載 `references/phase-2-script.md`
* `phase == "roughcut"` ➔ 加載 `references/phase-3-4-roughcut.md`
* `phase == "render"` ➔ 加載 `references/phase-5-render.md`
* `phase == "analytics"` ➔ 加載 `references/phase-6-analytics.md`

## 🛡️ 4. 全域安全紅線 (Global Guardrails & Autonomy)
1. **備份優先 (`MUST`)**：對 `拍帶/` 或 `歷史腳本/` 進行任何批次修改前，`MUST` 先備份至 `暫存檔/`，`MUST NOT` 直接覆寫原始正本。
2. **人類確認斷點 (`Human-in-the-Loop`)**：
   * 剔除 NG 片段前，`MUST` 列出時間軸清單並暫停等待使用者確認。
   * 執行大批量 Whisper 轉錄或批次算圖前，`MUST` 回報預估時間與額度消耗並取得同意。
3. **誠實回報 (`MUST`)**：測試失敗、腳本報錯或頻道數據下滑時，`MUST` 如實列出負面指標，嚴禁隱瞞或腦補。

## 🏁 5. 完成標準 (Definition of Done)
滿足以下所有條件方可結束當前階段任務：
- [ ] 1. 僅加載並嚴格執行目標 `phase` 對應之 `references/` 規範。
- [ ] 2. 所有高風險操作皆已取得人類確認且原始檔案已備份至 `暫存檔/`。
- [ ] 3. 對應階段之確定性驗證腳本（如 `scripts/audit_script.py`、`scripts/format_srt.py`）執行通過（Exit Code 0）。
- [ ] 4. 明確向使用者報告產出檔案路徑、異常警告與建議的下一階段指令。
