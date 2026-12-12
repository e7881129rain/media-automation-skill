# 📌 Phase 2: 品牌風格腳本與防幻覺審核 (Scriptwriting & Audit)

## 自主性等級：Medium Autonomy (嚴格接地寫作 + 確定性驗證)

## 執行規範
1. **風格與接地雙重鎖定 (`MUST`)**：
   * 讀取 `歷史腳本/` 內的頻道口吻規範（Hook 節奏、轉場習慣）。
   * **Strict Grounding**：所有數據、規格、價格 `MUST` 100% 源自 `素材/` 資料夾內已查證文件。若資料缺失，`MUST` 標註 `[待補充查證]`，嚴禁模型自行腦補。
2. **確定性程式除錯 (`MUST`)**：
   * 腳本初稿完成後，`MUST` 執行本地掃描腳本：
     ```bash
     python3 scripts/audit_script.py <draft_script.md>
     ```
   * 掃描標準：單句超過 60 字、或包含「總而言之」、「換句話說」、「眾所周知」等 AI 套話者，`MUST` 根據腳本輸出之行號重寫修正，直到腳本回傳 Exit Code 0。
3. **毒蛇觀眾審稿 (`Grill Me Audit`)**：
   * 切換為「極度沒耐心的毒蛇觀眾」視角，針對**前 30 秒 Hook**、資訊密度與廢話比例提出 3 點尖銳批評，並附帶修改後版本。
4. **定稿匯出 (`MUST`)**：
   * 輸出最終 Markdown 腳本至 `定稿腳本/`，若具備 Google Docs 連接器則同步上傳。

## Phase 2 終止條件 (Exit Criteria)
- `scripts/audit_script.py` 驗證通過（0 警告），且已完成毒蛇觀眾審稿與定稿存檔。
