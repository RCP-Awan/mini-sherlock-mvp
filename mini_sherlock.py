import sys
import urllib.request
import json
import concurrent.futures

def check_username(platform, url_template, username):
    url = url_template.format(username)
    try:
        req = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                return platform, url, True
    except Exception:
        pass
    return platform, url, False

def main():
    print("=== Mini Sherlock MVP ===")
    if len(sys.argv) < 2:
        print("Penggunaan: python mini_sherlock.py <username>")
        sys.exit(1)
        
    username = sys.argv[1]
    print(f"[*] Mencari akun untuk username: {username}...\n")
    
    platforms = {
        "GitHub": "https://github.com/{}",
        "Twitter": "https://twitter.com/{}",
        "Instagram": "https://instagram.com/{}",
        "Reddit": "https://www.reddit.com/user/{}",
        "Medium": "https://medium.com/@{}"
    }
    
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = {
            executor.submit(check_username, plat, tmpl, username): plat 
            for plat, tmpl in platforms.items()
        }
        for future in concurrent.futures.as_completed(futures):
            plat, url, found = future.result()
            if found:
                print(f"[+] Ditemukan di {plat}: {url}")
                results.append((plat, url))
            else:
                print(f"[-] Tidak ditemukan di {plat}")
                
    print(f"\nSelesai! Ditemukan {len(results)} profil.")

if __name__ == "__main__":
    main()
