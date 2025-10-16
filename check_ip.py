from onvif import ONVIFCamera
from zeep import Transport
import requests

# ===== 使用者輸入 =====
IP   = "192.168.1.11"   # 相機 IP
PORT = 8899             # 嘗試你掃到的埠（80 / 8899 / 8000 都可以測）
USER = "admin"          # ONVIF 帳號
PASS = ""       # ONVIF 密碼
# =======================

try:
    # 關閉 proxy/憑證驗證，避免卡住
    session = requests.Session()
    session.trust_env = False
    session.verify = False
    transport = Transport(session=session, timeout=5)

    cam = ONVIFCamera(IP, PORT, USER, PASS, transport=transport)

    # 嘗試建立 devicemgmt 服務
    dev = cam.create_devicemgmt_service()

    # 嘗試讀取設備資訊
    info = dev.GetDeviceInformation()
    print("✅ ONVIF 連線成功！")
    print("廠商:", info.Manufacturer)
    print("型號:", info.Model)
    print("韌體:", info.FirmwareVersion)
    print("序號:", info.SerialNumber)
    print("硬體ID:", info.HardwareId)

except Exception as e:
    print("❌ 無法讀取 ONVIF 資訊:", e)
