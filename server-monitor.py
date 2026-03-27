import psutil
import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import platform
import time

# ======================
# ⚙️ 設定區（請修改）
# ======================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_SENDER = "ex@gmail.com"
EMAIL_PASSWORD = "abcd abcd abcd abcd"   # ⚠️不是Gmail登入密碼
EMAIL_RECEIVER = "ex@gmail.com"


CPU_THRESHOLD = 90
RAM_THRESHOLD = 90
CHECK_INTERVAL = 60  # 秒

# ===== 寄信 =====
def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"[{datetime.now()}] ✅ 已發送信件: {subject}")
    except Exception as e:
        print(f"[{datetime.now()}] ❌ 寄信失敗:", e)

# ===== 取得電腦資訊 =====
def get_system_info():
    info = {
        "作業系統": platform.system() + " " + platform.release(),
        "CPU 核心數": psutil.cpu_count(logical=True),
        "記憶體總量": round(psutil.virtual_memory().total / (1024**3), 2),
        "硬碟總量": round(psutil.disk_usage('/').total / (1024**3), 2)
    }
    return info

# ===== 寄測試信並記錄資訊 =====
def send_test_email():
    sys_info = get_system_info()
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    body = f"""
🚀 測試信件

時間: {datetime.now()}

系統資訊:
作業系統: {sys_info['作業系統']}
CPU 核心數: {sys_info['CPU 核心數']}
記憶體總量: {sys_info['記憶體總量']} GB
硬碟總量: {sys_info['硬碟總量']} GB

目前資源使用率:
CPU: {cpu}%
RAM: {ram}%
硬碟使用率: {disk}%
"""
    send_email("📧 測試信件 - Server 資訊", body)

# ===== 主監控 =====
def monitor():
    alert_sent = False
    while True:
        cpu = psutil.cpu_percent(interval=1)
        ram = psutil.virtual_memory().percent

        print(f"[{datetime.now()}] CPU: {cpu}% | RAM: {ram}%")

        if cpu > CPU_THRESHOLD or ram > RAM_THRESHOLD:
            if not alert_sent:
                send_email(
                    "⚠️ Server 告警",
                    f"時間: {datetime.now()}\nCPU: {cpu}%\nRAM: {ram}%\n已超過閾值!"
                )
                alert_sent = True
        else:
            alert_sent = False

        time.sleep(CHECK_INTERVAL)

# ===== 啟動 =====
if __name__ == "__main__":
    print(f"[{datetime.now()}] 啟動監控，先寄測試信...")
    send_test_email()
    monitor()
