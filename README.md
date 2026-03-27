# 🖥️ Windows Server CPU / RAM 監控告警系統

一個簡單輕量的監控工具，當 **CPU 或 RAM 使用率超過 90%** 時，自動發送 Email 告警。
程式啟動時也會先發送一封「測試信」，包含伺服器基本資訊。

---

## ✨ 功能

* 📊 即時監控 CPU / RAM 使用率
* 🚨 超過閾值自動寄送 Email 告警
* 📧 啟動時自動發送測試信（含系統資訊）
* 🔁 避免重複寄信（恢復正常才會再次觸發）
* ⚡ 輕量、無需資料庫

---

## 📦 安裝需求

* Windows Server / Windows
* Python 3.x

安裝套件：

```bash
pip install psutil
```

---

## ⚙️ 設定

打開 `monitor_with_test.py`，修改以下內容：

```python
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_SENDER = "你的gmail@gmail.com"
EMAIL_PASSWORD = "你的應用程式密碼"
EMAIL_RECEIVER = "收信信箱"
```

---

## 🔐 Gmail 設定（必要）

⚠️ 不可使用一般密碼，必須使用「應用程式密碼」

設定步驟：

1. 開啟 Google 帳號「兩步驟驗證」
2. 建立「應用程式密碼」
3. 將密碼填入 `EMAIL_PASSWORD`

---

## ▶️ 執行

```bash
python monitor_with_test.py
```

---

## 🚀 啟動流程

程式啟動後會：

1. 📧 發送一封測試信（包含系統資訊）
2. 🔄 每 60 秒檢查一次系統資源
3. 🚨 若超過 90% → 發送告警信

---

## 📧 Email 內容

### 測試信包含：

* 作業系統
* CPU 核心數
* 記憶體總量
* 硬碟總量
* 即時 CPU / RAM / 硬碟使用率

### 告警信包含：

* 時間
* CPU 使用率
* RAM 使用率

---

## ⚠️ 告警邏輯

* CPU > 90% 或 RAM > 90% → 觸發告警
* 只會寄一次（避免洗信）
* 必須恢復正常後才會再次寄送

---

## 🔁 自動開機啟動（建議）

使用「工作排程器」：

1. 開啟：工作排程器
2. 建立工作
3. 觸發條件：開機時
4. 動作：

```
程式：python
參數：C:\你的路徑\monitor_with_test.py
```

---

## 📂 專案結構

```
monitor/
│
├── monitor_with_test.py
└── README.md
```

---

## 🧠 未來可擴充

* LINE / Telegram 通知
* Web 監控面板
* 多台伺服器監控
* 資源歷史紀錄

---

## 📜 License

MIT License

---

## 👨‍💻 作者

YW
