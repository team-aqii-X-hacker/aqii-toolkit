import os, socket, hashlib, re, urllib.request

# Colors
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
RESET = "\033[0m"
BOLD = "\033[1m"

os.system('clear')

print(GREEN + BOLD + r"""
 █████╗  ██████╗ ██╗██╗
██╔══██╗██╔═══██╗██║██║
███████║██║   ██║██║██║
██╔══██║██║▄▄ ██║██║██║
██║  ██║╚██████╔╝██║██║
╚═╝  ╚═╝ ╚══▀▀═╝ ╚═╝╚═╝
""" + RESET)

print(RED + BOLD + r"""
██╗  ██╗ █████╗  ██████╗██╗  ██╗███████╗██████╗ 
██║  ██║██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
███████║███████║██║     █████╔╝ █████╗  ██████╔╝
██╔══██║██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
""" + RESET)

print(BLUE + BOLD + "      ETHICAL HACKER TOOLKIT v2.0" + RESET)
print(YELLOW + "      Follow: @mr_aqii_hacker" + RESET)
print(CYAN + "      For Education / Your Own Website Only" + RESET)
print(MAGENTA + "="*50 + RESET)

def website_scanner():
    site = input(CYAN + "\nEnter Website (example.com): " + RESET).replace("https://","").replace("http://","").strip("/")
    try:
        ip = socket.gethostbyname(site)
        print(GREEN + f"[+] IP Address: {ip}" + RESET)
        print(GREEN + "[+] Website is ONLINE" + RESET)
        try:
            req = urllib.request.urlopen("https://"+site, timeout=5)
            print(GREEN + "[+] HTTPS Secure: YES" + RESET)
            print(BLUE + f"[+] Server: {req.headers.get('Server','Hidden')}" + RESET)
            print(YELLOW + f"[+] Status Code: {req.getcode()}" + RESET)
        except:
            print(RED + "[!] HTTPS Secure: NO" + RESET)
    except:
        print(RED + "[-] Website Not Found / Offline" + RESET)

def port_scanner():
    host = input(CYAN + "\nEnter Your IP / Host (127.0.0.1): " + RESET)
    print(YELLOW + "Scanning common ports..." + RESET)
    for port in [21,22,23,25,53,80,110,443,3306,8080]:
        s = socket.socket()
        s.settimeout(0.5)
        if s.connect_ex((host, port)) == 0:
            print(GREEN + f"[+] Port {port} is OPEN" + RESET)
        s.close()
    print(BLUE + "[*] Scan Complete" + RESET)

def subdomain_finder():
    domain = input(CYAN + "\nEnter Domain (example.com): " + RESET)
    subs = ["www","mail","ftp","admin","blog","dev","test","api","shop","m"]
    for sub in subs:
        host = f"{sub}.{domain}"
        try:
            ip = socket.gethostbyname(host)
            print(GREEN + f"[+] Found: {host} -> {ip}" + RESET)
        except:
            pass
    print(BLUE + "[*] Search Complete" + RESET)

def hash_checker():
    text = input(CYAN + "\nEnter Your Password/Text: " + RESET)
    print(YELLOW + "MD5:    " + RESET, hashlib.md5(text.encode()).hexdigest())
    print(CYAN + "SHA1:   " + RESET, hashlib.sha1(text.encode()).hexdigest())
    print(MAGENTA + "SHA256: " + RESET, hashlib.sha256(text.encode()).hexdigest())
    if len(text) < 8:
        print(RED + "[!] Password is WEAK, make it longer" + RESET)
    else:
        print(GREEN + "[+] Password length is good" + RESET)

def admin_finder():
    site = input(CYAN + "\nEnter Your Website (example.com): " + RESET).replace("https://","").replace("http://","").strip("/")
    paths = ["/admin","/login","/admin/login","/wp-admin","/dashboard"]
    for p in paths:
        url = "https://" + site + p
        try:
            code = urllib.request.urlopen(url, timeout=3).getcode()
            print(GREEN + f"[+] Found: {url} [{code}]" + RESET)
        except:
            print(RED + f"[-] Not Found: {p}" + RESET)

def email_checker():
    email = input(CYAN + "\nEnter Email: " + RESET)
    if re.match(r"[^@]+@[^@]+\.[^@]+", email):
        domain = email.split("@")[1]
        print(GREEN + "[+] Email format is correct" + RESET)
        try:
            print(BLUE + "[+] Domain IP: " + RESET, socket.gethostbyname(domain))
        except:
            print(RED + "[-] Domain looks fake" + RESET)
    else:
        print(RED + "[-] Wrong email format" + RESET)

while True:
    print(BLUE + BOLD + "\n[1] Website Security Scanner" + RESET)
    print(CYAN + "[2] Port Scanner" + RESET)
    print(YELLOW + "[3] Subdomain Finder" + RESET)
    print(MAGENTA + "[4] Hash Checker" + RESET)
    print(GREEN + "[5] Admin Panel Finder" + RESET)
    print(WHITE + "[6] Email Checker" + RESET)
    print(RED + "[0] Exit" + RESET)
    
    choice = input(GREEN + BOLD + "\nAQII > Choose Number: " + RESET)
    if choice == "1": website_scanner()
    elif choice == "2": port_scanner()
    elif choice == "3": subdomain_finder()
    elif choice == "4": hash_checker()
    elif choice == "5": admin_finder()
    elif choice == "6": email_checker()
    elif choice == "0":
        print(RED + "Good Bye Hacker!" + RESET)
        break
    else:
        print(RED + "Wrong Number!" + RESET)
    input(YELLOW + "\nPress Enter for Menu..." + RESET)
