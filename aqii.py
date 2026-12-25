import os, socket, hashlib, re, urllib.request, ssl

os.system('clear')
print("\033[92m")
print(r"""
 █████╗  ██████╗ ██╗██╗
██╔══██╗██╔═══██╗██║██║
███████║██║   ██║██║██║
██╔══██║██║▄▄ ██║██║██║
██║  ██║╚██████╔╝██║██║
╚═╝  ╚═╝ ╚══▀▀═╝ ╚═╝╚═╝
██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗ 
██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
███████║███████║██║     █████╔╝ █████╗  ██████╔╝
██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
""")
print("      ETHICAL HACKER TOOLKIT v1.0")
print("      Follow: @mr_aqii_hacker")
print("      For Education / Apni Website Ke Liye Only")
print("="*50)

def website_scanner():
    site = input("\nWebsite likho (example.com): ").replace("https://","").replace("http://","").strip("/")
    try:
        ip = socket.gethostbyname(site)
        print(f"[+] IP Address: {ip}")
        print(f"[+] Website ONLINE hai")
        try:
            req = urllib.request.urlopen("https://"+site, timeout=5)
            print(f"[+] HTTPS Secure: YES ✅")
            print(f"[+] Server: {req.headers.get('Server','Hidden')}")
            print(f"[+] Status Code: {req.getcode()}")
        except:
            print("[!] HTTPS Secure: NO / Check karo ❌")
    except:
        print("[-] Website nahi mili / Offline hai")

def port_scanner():
    host = input("\nApna IP / Host likho (127.0.0.1): ")
    print("Scanning common ports...")
    for port in [21,22,23,25,53,80,110,443,3306,8080]:
        s = socket.socket()
        s.settimeout(0.5)
        if s.connect_ex((host, port)) == 0:
            print(f"[+] Port {port} OPEN hai")
        s.close()
    print("[*] Scan Complete")

def subdomain_finder():
    domain = input("\nDomain likho (example.com): ")
    subs = ["www","mail","ftp","admin","blog","dev","test","api","shop","m"]
    for sub in subs:
        host = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(host)
            print(f"[+] Mila: {host} -> {ip}")
        except:
            pass
    print("[*] Search Complete")

def hash_checker():
    text = input("\nApna password/text likho: ")
    print("MD5:    ", hashlib.md5(text.encode()).hexdigest())
    print("SHA1:   ", hashlib.sha1(text.encode()).hexdigest())
    print("SHA256: ", hashlib.sha256(text.encode()).hexdigest())
    if len(text) < 8:
        print("[!] Password WEAK hai, lamba karo")
    else:
        print("[+] Password length theek hai")

def admin_finder():
    site = input("\nApni website likho (example.com): ").replace("https://","").replace("http://","").strip("/")
    paths = ["/admin","/login","/admin/login","/wp-admin","/dashboard"]
    for p in paths:
        url = "https://" + site + p
        try:
            code = urllib.request.urlopen(url, timeout=3).getcode()
            print(f"[+] Mila: {url} [{code}]")
        except:
            print(f"[-] Nahi mila: {p}")

def email_checker():
    email = input("\nEmail likho: ")
    if re.match(r"[^@]+@[^@]+\.[^@]+", email):
        domain = email.split("@")[1]
        print("[+] Email format sahi hai ✅")
        try:
            print("[+] Domain IP:", socket.gethostbyname(domain))
        except:
            print("[-] Domain fake lagta hai ❌")
    else:
        print("[-] Email galat likha hai ❌")

while True:
    print("\n[1] Website Security Scanner")
    print("[2] Port Scanner")
    print("[3] Subdomain Finder")
    print("[4] Hash Checker")
    print("[5] Admin Panel Finder")
    print("[6] Email Checker")
    print("[0] Exit")
    choice = input("\nAQII > Apna number chuno: ")
    if choice == "1": website_scanner()
    elif choice == "2": port_scanner()
    elif choice == "3": subdomain_finder()
    elif choice == "4": hash_checker()
    elif choice == "5": admin_finder()
    elif choice == "6": email_checker()
    elif choice == "0":
        print("Allah Hafiz Hacker 😈")
        break
    else:
        print("Galat number!")
    input("\nEnter dabao menu ke liye...")
