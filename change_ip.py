from onvif import ONVIFCamera
from zeep import Transport
import requests

# ---- 使用者輸入 ----
IP = input("請輸入相機目前的 IP: ").strip()
NEW_IP = input("請輸入要設定的新 IP: ").strip()
PORT = 8899
USER, PASS = "admin", ""

# ---- 網路參數 ----
NETMASK = "255.255.255.0"   # 轉換成 Prefix = 24
GATEWAY = "192.168.1.1"

def mask2prefix(m: str) -> int:
    return sum(bin(int(o)).count("1") for o in m.split("."))

# ---- Transport 避免 Proxy 問題 ----
session = requests.Session()
session.trust_env = False
session.verify = False
transport = Transport(session=session, timeout=6)

cam = ONVIFCamera(IP, PORT, USER, PASS, transport=transport)
dev = cam.create_devicemgmt_service()

# ---- 查詢網路介面 ----
res = dev.GetNetworkInterfaces()

# ---- 修改設定 ----
dev.SetNetworkInterfaces({
    "InterfaceToken": "eth0",   # 需確認實際值
    "NetworkInterface": {
        "IPv4": {
            "Enabled": True,
            "Manual": [{
                "Address": NEW_IP,
                "PrefixLength": mask2prefix(NETMASK)
            }],
            "DHCP": False
        }
    }
})

input("IP 修改指令送出完成，請重新開機相機。按下任意鍵離開程式...")
