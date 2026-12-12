# 🎬 Media Automation Skill Suite

專為 **Google Antigravity** 與 **Claude Code CLI** 打造的跨平台自媒體全自動化工作流 Skill。採用新一代 Skill 設計規範（Precise Triggering、Progressive Disclosure、Graduated Autonomy、Definition of Done），將選題雷達、防幻覺腳本審核、本地語音聽打無損粗剪、NLE 連動、無頭字卡渲染與 YouTube 數據復盤模組化拆解，避免單一指令檔 Context 肥大與執行幻覺。

---

## 📁 專案結構

```text
media-automation-skill/
├── README.md                          ← 專案說明與跨平台部署指南
├── LICENSE                            ← MIT 授權條款
├── SKILL.md                           ← 主控路由規範（Antigravity / Claude Code 共用核心）
├── references/                        ← 隨需加載階段 SOP 與領域規則（Progressive Disclosure）
│   ├── phase-1-research.md            ← 階段一：情報雷達與雙軌選題庫規範
│   ├── phase-2-script.md              ← 階段二：嚴格接地寫稿與毒蛇審稿 SOP
│   ├── phase-3-4-roughcut.md          ← 階段三～四：Faster-Whisper 聽打、0.8s 粗剪與 FCP7XML/SRT 匯出
│   ├── phase-5-render.md              ← 階段五：Edge Headless 透明字卡與字幕格式化規則
│   └── phase-6-analytics.md           ← 階段六：YouTube CSV 交叉診斷與 SOP 自進化反饋
└── scripts/                           ← 確定性本機執行腳本骨架
    ├── audit_script.py                ← 腳本長句 (>60字) 與 AI 套話掃描器
    └── format_srt.py                  ← 繁中字幕 16 字斷行與標點符號清洗器
```

---

## 🔒 核心架構設計 (Design Invariants)

1. **漸進式揭露 (Progressive Disclosure)**：主檔 `SKILL.md` 僅保留路由邏輯、安全紅線與 DoD；各階段執行細節抽離至 `references/`，執行特定階段時方才讀取對應檔案。
2. **分級自主性 (Graduated Autonomy)**：
   - **High Autonomy**：選題發想、毒蛇審稿。
   - **Medium Autonomy**：腳本撰寫、CSV 數據診斷（強制遵循模板）。
   - **Low Autonomy (Human-in-the-Loop)**：NG 片段剔除確認、批次覆寫檔案、高算力排程（`MUST` 暫停等待人類確認）。
3. **本機工具鏈修正**：修復硬體推論衝突（CPU 推論強制使用 `int8` 而非 `float16`），並明確區分本地 `.xlsx` 與雲端 Google Sheets 同步邊界。

---

## 🚀 快速部署指南

### 1. Claude Code CLI 環境
將套件複製至專案或全域 `.claude/skills/` 目錄下：

```bash
mkdir -p .claude/skills/media-automation
cp -r SKILL.md references scripts .claude/skills/media-automation/
```

**觸發範例**：
- `使用 media-automation 執行 phase=roughcut，處理 拍帶/ 資料夾`
- `啟動 media-automation phase=script，根據 素材/ 撰寫腳本`

### 2. Google Antigravity 環境
將本資料夾匯入 Antigravity 工作區或 Skill 目錄，確保本機已安裝以下依賴：
- `FFmpeg`、`Python 3.10+`、`faster-whisper`、`opencc-python-reimplemented`、`Microsoft Edge`

---

## 📄 授權條款
本專案採用 **MIT License** 授權釋出，詳見 [LICENSE](LICENSE)。
