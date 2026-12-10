import socket
from datetime import datetime

def scan_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((host, port))
        s.close()
        return result == 0
    except:
        return False

def main():
    print("🔍 PORT SCANNER - Encryption Enchanter")
    print("=" * 40)
    host = input("Introdu IP / domeniu (ex: 127.0.0.1 sau google.com): ")
    print(f"\nScanam {host}...\nStart: {datetime.now()}\n")

    common_ports = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        443: "HTTPS",
        3306: "MySQL",
        3389: "RDP",
        8080: "HTTP-Proxy"
    }

    open_ports = []
    for port, service in common_ports.items():
        if scan_port(host, port):
            print(f"✅ Port {port} ({service}) - DESCHIS")
            open_ports.append(port)
        else:
            print(f"❌ Port {port} ({service}) - inchis")

    print(f"\n📊 Rezultat: {len(open_ports)} porturi deschise din {len(common_ports)}")
    if open_ports:
        print(f"⚠️ Atentie! Porturi deschise: {open_ports}")
        print("Inchide porturile pe care nu le folosesti!")
    else:
        print("✅ Sigur! Niciun port comun deschis.")

if __name__ == "__main__":
    main()
