pyinstaller change_ip.spec
<div align="center">
  <h1><b>PoE Camera IP Changer</b></h1>
  <p>
    🧩 A lightweight utility for automatically modifying IP addresses of PoE cameras via ONVIF protocol.

  </p>
</div>

---

## 📘 Project Overview

輕量化工具，用於透過 ONVIF 通訊協定快速變更 PoE 網路攝影機的 IP 位址。

---

## 🚀 安裝環境

### 系統需求
- Windows 10 / Ubuntu 22.04
- Python 3.10 以上版本

### 安裝步驟
```bash
# 建立虛擬環境（可選）
conda create --name changeip python=3.10 -y
conda activate changeip

# 1️⃣ Install dependencies
pip install onvif_zeep==0.2.12 zeep requests lxml defusedxml isodate

# 2️⃣ (Optional) Build executable
pyinstaller change_ip.spec
```