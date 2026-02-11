# 🛡️ CYBERSECURITY LEARNING ROADMAP
## Mentor Guide — Kali Linux + MacBook Air M2

> **Selamat datang!** Ini adalah panduan belajar cybersecurity step-by-step.
> Kamu sudah kenal Python, ping, nslookup — itu fondasi yang bagus!
> Sekarang kita bangun dari situ.

---

## 📋 STATUS KAMU SEKARANG

| Skill | Level |
|-------|-------|
| Python | ✅ Dasar |
| Ping | ✅ Bisa |
| Nslookup | ✅ Bisa |
| Kali Linux | ✅ Terinstall |
| MacBook Air M2 | ✅ Perangkat utama |

---

## 🗺️ ROADMAP BELAJAR (6 MODUL)

### FASE 1: RECONNAISSANCE & INFORMATION GATHERING (Minggu 1-2)
📁 `modul_01_recon/`

Kamu sudah bisa ping dan nslookup. Sekarang kita perluas:

- [ ] **Passive Recon** — Kumpulkan info tanpa menyentuh target
  - WHOIS lookup
  - DNS enumeration
  - Google dorking
  - Shodan search
- [ ] **Active Recon** — Scan langsung ke target (di lab sendiri!)
  - Port scanning (Nmap)
  - Service detection
  - OS fingerprinting
- [ ] **Python untuk Recon** — Buat tool sendiri
  - DNS resolver otomatis
  - Port scanner sederhana
  - Subdomain finder

**Tools yang dipelajari:** `nmap`, `whois`, `dig`, `theHarvester`, `recon-ng`

---

### FASE 2: NETWORK SECURITY (Minggu 3-4)
📁 `modul_02_network/`

- [ ] **Dasar Jaringan**
  - TCP/IP model
  - OSI layer
  - Protokol penting (HTTP, HTTPS, DNS, FTP, SSH)
- [ ] **Network Sniffing & Analysis**
  - Wireshark / tcpdump
  - Analisis paket
  - Deteksi traffic mencurigakan
- [ ] **Network Attacks (Lab)**
  - ARP spoofing (konsep)
  - Man-in-the-Middle (konsep)
  - Network scanning

**Tools yang dipelajari:** `wireshark`, `tcpdump`, `netcat`, `arp-scan`

---

### FASE 3: CRYPTOGRAPHY & PASSWORD SECURITY (Minggu 5-6)
📁 `modul_03_crypto/`

- [ ] **Dasar Kriptografi**
  - Hashing (MD5, SHA256)
  - Symmetric encryption (AES)
  - Asymmetric encryption (RSA)
- [ ] **Password Security**
  - Cara password disimpan
  - Password cracking (konsep)
  - Password strength checker
- [ ] **Python Crypto Tools**
  - Hash generator/checker
  - File encryptor
  - Password analyzer

**Tools yang dipelajari:** `hashcat`, `john`, `openssl`

---

### FASE 4: WEB APPLICATION SECURITY (Minggu 7-8)
📁 `modul_04_web/`

- [ ] **OWASP Top 10**
  - SQL Injection
  - XSS (Cross-Site Scripting)
  - CSRF
  - Broken Authentication
- [ ] **Web Recon**
  - Directory bruteforcing
  - Header analysis
  - Technology fingerprinting
- [ ] **Practice Labs**
  - DVWA (Damn Vulnerable Web App)
  - WebGoat
  - HackTheBox / TryHackMe

**Tools yang dipelajari:** `burpsuite`, `nikto`, `dirb`, `sqlmap`

---

### FASE 5: DIGITAL FORENSICS & LOG ANALYSIS (Minggu 9-10)
📁 `modul_05_forensic/`

- [ ] **File Analysis**
  - Metadata extraction
  - File signature analysis
  - Steganography dasar
- [ ] **Log Analysis**
  - Membaca system logs
  - Deteksi intrusion dari log
  - Automated log parser
- [ ] **Memory & Disk Forensics** (intro)
  - Volatility framework
  - Disk imaging konsep

**Tools yang dipelajari:** `exiftool`, `binwalk`, `volatility`, `autopsy`

---

### FASE 6: CTF & REAL PRACTICE (Ongoing)

- [ ] **Capture The Flag**
  - PicoCTF (pemula)
  - HackTheBox (menengah)
  - TryHackMe (guided)
- [ ] **Bug Bounty** (setelah siap)
  - HackerOne
  - Bugcrowd
- [ ] **Sertifikasi** (opsional)
  - CompTIA Security+
  - CEH (Certified Ethical Hacker)
  - OSCP (advanced)

---

## 🖥️ SETUP KALI LINUX DI MACBOOK AIR M2

### Opsi 1: UTM (Recommended untuk M2)
```bash
# Download UTM dari https://mac.getutm.app/
# Download Kali Linux ARM64 ISO
# Buat VM baru di UTM dengan:
# - RAM: 4GB minimum
# - Storage: 40GB minimum
# - Network: Bridged
```

### Opsi 2: Docker
```bash
# Install Docker Desktop for Mac (Apple Silicon)
docker pull kalilinux/kali-rolling
docker run -it kalilinux/kali-rolling /bin/bash

# Install tools yang dibutuhkan
apt update && apt install -y kali-tools-top10
```

### Opsi 3: Parallels Desktop
```bash
# Download Parallels Desktop
# Download Kali Linux ARM64
# Ikuti wizard instalasi
```

---

## 📁 STRUKTUR FOLDER PROJECT INI

```
cybersec-mentor/
├── ROADMAP.md              ← Kamu di sini!
├── modul_01_recon/         ← Reconnaissance tools & exercises
│   ├── 01_dns_recon.py
│   ├── 02_port_scanner.py
│   ├── 03_subdomain_finder.py
│   ├── 04_whois_lookup.py
│   └── LATIHAN.md
├── modul_02_network/       ← Network security
│   ├── 01_packet_sniffer.py
│   ├── 02_network_scanner.py
│   ├── 03_banner_grabber.py
│   └── LATIHAN.md
├── modul_03_crypto/        ← Cryptography & passwords
│   ├── 01_hash_tools.py
│   ├── 02_password_checker.py
│   ├── 03_file_encryptor.py
│   ├── 04_caesar_cipher.py
│   └── LATIHAN.md
├── modul_04_web/           ← Web security
│   ├── 01_header_analyzer.py
│   ├── 02_dir_scanner.py
│   ├── 03_xss_scanner.py
│   ├── 04_vuln_web_server.py
│   └── LATIHAN.md
├── modul_05_forensic/      ← Digital forensics
│   ├── 01_metadata_extractor.py
│   ├── 02_log_analyzer.py
│   ├── 03_file_signature.py
│   └── LATIHAN.md
├── cheatsheets/            ← Quick reference
│   ├── nmap_cheatsheet.md
│   ├── linux_commands.md
│   └── python_security.md
└── labs/                   ← Practice environments
    └── setup_lab.py
```

---

## ⚠️ ATURAN PENTING

1. **SELALU gunakan lab sendiri** — Jangan scan/attack target tanpa izin
2. **Belajar untuk defend, bukan attack** — Tujuan utama adalah melindungi
3. **Dokumentasikan semua** — Catat apa yang kamu pelajari
4. **Practice legally** — Gunakan platform CTF resmi
5. **Pasal 30 UU ITE** — Akses ilegal ke sistem komputer = pidana

---

## 🚀 MULAI DARI MANA?

**Langkah pertama kamu:**
1. Buka `modul_01_recon/LATIHAN.md`
2. Jalankan `python3 modul_01_recon/01_dns_recon.py`
3. Ikuti instruksi di setiap file
4. Selesaikan latihan di `LATIHAN.md`

**Selamat belajar! 💪**
