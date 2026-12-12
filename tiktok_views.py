# tiktok_views.py
import requests
import random
import time
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

USER_AGENTS = [
    "Mozilla/5.0 (Linux; Android 10; SM-A205U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 11; Pixel 4a) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.131 Mobile Safari/537.36",
    "Mozilla/5.0 (Linux; Android 12; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.104 Mobile Safari/537.36",
    "Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.5481.153 Mobile Safari/537.36",
]

PROXIES = [
    # أضف بروكسيات هنا لو لزم الأمر:
    # {"http": "http://user:pass@ip:port", "https": "http://user:pass@ip:port"},
]

def send_view(video_url, proxy=None):
    session = requests.Session()
    session.headers.update({
        "User-Agent": random.choice(USER_AGENTS),
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "ar-EG,ar;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "Referer": "https://www.tiktok.com/",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "cross-site",
        "Sec-Fetch-User": "?1",
    })

    try:
        resp = session.get(video_url, proxies=proxy, timeout=20, allow_redirects=True)
        if resp.status_code == 200:
            return True, resp.status_code
        return False, resp.status_code
    except Exception as e:
        return False, str(e)

def main():
    parser = argparse.ArgumentParser(description="أداة بايثون لرشق مشاهدات تيك توك")
    parser.add_argument("-u", "--url", required=True, help="رابط فيديو تيك توك")
    parser.add_argument("-n", "--count", type=int, default=100, help="عدد المشاهدات المطلوبة")
    parser.add_argument("-t", "--threads", type=int, default=10, help="عدد الخيوط المتزامنة")
    args = parser.parse_args()

    success = 0
    failed = 0

    print(f"البدء في إرسال {args.count} طلب مشاهدة إلى: {args.url}\n")

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = []
        for i in range(args.count):
            proxy = random.choice(PROXIES) if PROXIES else None
            futures.append(executor.submit(send_view, args.url, proxy))

        for future in as_completed(futures):
            ok, detail = future.result()
            if ok:
                success += 1
                print(f"[+] مشاهدة ناجحة ({detail})")
            else:
                failed += 1
                print(f"[-] فشل ({detail})")
            time.sleep(random.uniform(1.0, 3.0))

    print(f"\nالنهاية: نجاح {success} | فشل {failed}")

if __name__ == "__main__":
    main()