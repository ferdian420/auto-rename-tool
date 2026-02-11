# Module 1: Networking Fundamentals

## Overview
Networking is the foundation of cybersecurity. You need to understand how systems communicate before you can secure or attack them.

## Topics Covered

### 1. The OSI Model & TCP/IP
Understanding the layers of network communication

### 2. IP Addressing & Subnetting
How devices are identified on networks

### 3. Protocols Deep Dive
TCP, UDP, ICMP, DNS, HTTP/HTTPS

### 4. Network Tools
ping, nslookup, dig, traceroute, netstat

## Lesson 1: Understanding ping

You already know `ping` - let's understand what it really does!

### What is ping?

`ping` sends ICMP (Internet Control Message Protocol) packets to test:
- If a host is alive (reachable)
- Network latency (how long packets take)
- Packet loss

### Hands-on Exercise

```bash
# Basic ping
ping google.com

# Ping with count (send only 4 packets)
ping -c 4 google.com

# Ping with larger packet size (testing MTU)
ping -s 1000 google.com

# Ping sweep (check multiple hosts) - useful for reconnaissance
for ip in 192.168.1.{1..254}; do
    ping -c 1 -W 1 $ip | grep "64 bytes" &
done
```

### What ping reveals to attackers:
- Host is online and responsive
- Operating system (through TTL values)
  - TTL 64 = Linux/Unix
  - TTL 128 = Windows
  - TTL 255 = Cisco/Network device
- Network latency and stability

### Security implications:
- Many organizations block ICMP to prevent scanning
- Firewalls may drop ping packets
- Attackers use ping sweeps to find live hosts

## Lesson 2: Understanding nslookup & DNS

DNS translates domain names to IP addresses - it's the internet's phone book.

### nslookup basics

```bash
# Simple DNS lookup
nslookup google.com

# Query specific DNS server
nslookup google.com 8.8.8.8

# Find mail servers (MX records)
nslookup -type=MX google.com

# Find name servers (NS records)
nslookup -type=NS google.com

# Reverse DNS lookup (IP to domain)
nslookup 8.8.8.8
```

### More advanced DNS reconnaissance

```bash
# Using dig (more powerful than nslookup)
dig google.com

# Get all DNS records
dig google.com ANY

# Query specific record types
dig google.com A      # IPv4 address
dig google.com AAAA   # IPv6 address
dig google.com MX     # Mail servers
dig google.com TXT    # Text records (often security-related)
dig google.com NS     # Name servers

# DNS zone transfer attempt (usually blocked, but worth trying)
dig @ns1.example.com example.com AXFR
```

### What DNS reveals to attackers:
- IP addresses of servers
- Mail server locations
- Subdomains (through various techniques)
- Technology stack (through TXT records)
- CDN usage
- Geographic locations

## Lesson 3: Network Scanning Basics

### Using netstat

```bash
# Show all active connections
netstat -an

# Show listening ports
netstat -tuln

# Show which programs are using which ports
sudo netstat -tulnp

# Show routing table
netstat -r
```

### Port scanning concept

Ports are like doors on a building:
- Port 80: HTTP (web traffic)
- Port 443: HTTPS (encrypted web)
- Port 22: SSH (remote login)
- Port 21: FTP (file transfer)
- Port 25: SMTP (email)
- Port 3306: MySQL database
- Port 5432: PostgreSQL database

### Basic port check with netcat

```bash
# Install netcat if needed
sudo apt install netcat

# Check if a port is open
nc -zv google.com 80
nc -zv google.com 443

# Banner grabbing (identify service)
nc google.com 80
# Then type: HEAD / HTTP/1.0
# Press Enter twice

# Listen on a port (for testing)
nc -lvnp 4444
```

## Lesson 4: Understanding traceroute

```bash
# Trace the route packets take to reach a host
traceroute google.com

# Use TCP instead of ICMP (sometimes bypasses firewalls)
sudo traceroute -T google.com

# Specify port
sudo traceroute -T -p 443 google.com
```

### What traceroute reveals:
- Network path to target
- Routers and hops along the way
- Geographic location of servers
- Firewall locations (where packets stop)
- Network architecture

## Practice Lab

### Lab 1: Reconnaissance on your own network

```bash
# 1. Find your IP address
ip addr show
ifconfig

# 2. Find your default gateway
ip route show
route -n

# 3. Scan your local network
# First, identify your network range (e.g., 192.168.1.0/24)

# 4. Ping sweep to find live hosts
for ip in 192.168.1.{1..254}; do
    ping -c 1 -W 1 $ip > /dev/null && echo "$ip is up" &
done
wait

# 5. Check your own open ports
sudo netstat -tulnp
```

### Lab 2: DNS Investigation

```bash
# Pick a website (use a site you own or public sites for education)

# 1. Basic lookup
nslookup example.com

# 2. Find mail servers
dig example.com MX

# 3. Find name servers
dig example.com NS

# 4. Look for interesting TXT records
dig example.com TXT

# 5. Try to find subdomains (manual)
for sub in www mail ftp admin dev staging api; do
    dig $sub.example.com | grep -v "NXDOMAIN" && echo "Found: $sub.example.com"
done
```

## Key Concepts to Master

1. **OSI Model Layers**:
   - Layer 1: Physical (cables, signals)
   - Layer 2: Data Link (MAC addresses, switches)
   - Layer 3: Network (IP addresses, routers)
   - Layer 4: Transport (TCP/UDP, ports)
   - Layer 5-7: Application layers (HTTP, DNS, etc.)

2. **TCP vs UDP**:
   - TCP: Reliable, connection-based (like phone call)
   - UDP: Fast, connectionless (like sending postcards)

3. **IP Addressing**:
   - IPv4: 192.168.1.1 (32-bit)
   - Private ranges: 192.168.x.x, 10.x.x.x, 172.16-31.x.x
   - Public vs Private IPs

4. **Common Ports** (memorize these):
   - 21: FTP
   - 22: SSH
   - 23: Telnet
   - 25: SMTP
   - 53: DNS
   - 80: HTTP
   - 443: HTTPS
   - 3389: RDP
   - 3306: MySQL
   - 5432: PostgreSQL

## Quiz

Test yourself:

1. What protocol does ping use?
2. What does TTL stand for and what information can it reveal?
3. What is the difference between TCP and UDP?
4. What DNS record type is used for mail servers?
5. What is a port in networking terms?
6. Name 5 common ports and their services
7. What is the private IP address range for home networks?

## Next Steps

Once you're comfortable with these concepts, move to:
- [Module 2: Linux Command Line Mastery](../02-linux-basics/README.md)
- [Module 3: Python Security Scripting](../03-python-security/README.md)

## Additional Resources

- **Cybrary**: Free networking courses
- **Professor Messer**: Network+ videos (free on YouTube)
- **Wireshark Tutorial**: Packet analysis tool
- **TryHackMe - Networking Module**: Hands-on practice
