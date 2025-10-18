# عمار عبدالله لطيف خلف (كروب B)

import hashlib
import requests
import time

def check_password_pwned(password):

    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    first5, tail = sha1_password[:5], sha1_password[5:]
    url = f"https://api.pwnedpasswords.com/range/{first5}"
    headers = {'User-Agent': 'MyPwnedChecker/1.0'}
    response = requests.get(url, headers=headers, timeout=10)

    if response.status_code != 200:
        raise RuntimeError(f"Error fetching data: {response.status_code}")

    for line in response.text.splitlines():
        h, count = line.split(':')
        if h == tail:
            return int(count)
    return 0

def main():
    print("Password checker — اكتب 'exit' للخروج مباشرة.")
    while True:
        pwd = input("\nأدخل كلمة المرور للفحص: ").strip()
        if not pwd:
            print("لم تُدخل كلمة. حاول مرة أخرى.")
            continue
        if pwd.lower() == 'exit':
            print("تم الإنهاء.")
            break

        try:
            count = check_password_pwned(pwd)
        except Exception as e:
            print(f"حدث خطأ أثناء الاتصال: {e}")
    
            time.sleep(1)
            continue

        if count > 0:
            print(f"كلمة المرور ظهرت {count} مرة/مرات في تسريبات.")
        else:
            print("كلمة المرور لم تُعثر في تسريبات معروفة.")

        again = input("هل تريد فحص كلمة أخرى؟ (Y/n): ").strip().lower()
        if again in ('n', 'no'):
            print("حسناً، تم الإنهاء.")
            break

if __name__ == "__main__":
    main()
