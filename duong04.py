#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import random
import os
import subprocess
import json
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# --- CẤU HÌNH ---
# Để tránh lỗi EOF khi chạy curl | python, ta điền mã giới thiệu trực tiếp ở đây
# Nếu không có thì để trống ""
REFERRAL_CODE_DEFAULT = "" 

VIETNAMESE_FIRST_NAMES = [
    'Anh', 'Bảo', 'Châu', 'Dũng', 'Đức', 'Giang', 'Hà', 'Hải', 'Hiếu', 'Hoàng',
    'Hùng', 'Huy', 'Khánh', 'Khoa', 'Kiên', 'Linh', 'Long', 'Mai', 'Minh', 'Nam',
    'Ngọc', 'Nhung', 'Phong', 'Phương', 'Quang', 'Quyên', 'Sơn', 'Tâm', 'Thảo', 'Thư',
    'Trâm', 'Trinh', 'Trung', 'Tuấn', 'Tú', 'Uyên', 'Vân', 'Việt', 'Xuân', 'Yến'
]

VIETNAMESE_LAST_NAMES = [
    'Nguyễn', 'Trần', 'Lê', 'Phạm', 'Hoàng', 'Huỳnh', 'Phan', 'Vũ', 'Võ', 'Đặng',
    'Bùi', 'Đỗ', 'Hồ', 'Ngô', 'Dương', 'Lý'
]

FIXED_PASSWORDS = ['tdk12309', 'tdk12308', 'tdk12307', 'tdk12311']

def remove_vietnamese_accents(text):
    accent_map = {
        'à': 'a', 'á': 'a', 'ả': 'a', 'ã': 'a', 'ạ': 'a',
        'ă': 'a', 'ằ': 'a', 'ắ': 'a', 'ẳ': 'a', 'ẵ': 'a', 'ặ': 'a',
        'â': 'a', 'ầ': 'a', 'ấ': 'a', 'ẩ': 'a', 'ẫ': 'a', 'ậ': 'a',
        'è': 'e', 'é': 'e', 'ẻ': 'e', 'ẽ': 'e', 'ẹ': 'e',
        'ê': 'e', 'ề': 'e', 'ế': 'e', 'ể': 'e', 'ễ': 'e', 'ệ': 'e',
        'ì': 'i', 'í': 'i', 'ỉ': 'i', 'ĩ': 'i', 'ị': 'i',
        'ò': 'o', 'ó': 'o', 'ỏ': 'o', 'õ': 'o', 'ọ': 'o',
        'ô': 'o', 'ồ': 'o', 'ố': 'o', 'ổ': 'o', 'ỗ': 'o', 'ộ': 'o',
        'ơ': 'o', 'ờ': 'o', 'ớ': 'o', 'ở': 'o', 'ỡ': 'o', 'ợ': 'o',
        'ù': 'u', 'ú': 'u', 'ủ': 'u', 'ũ': 'u', 'ụ': 'u',
        'ư': 'u', 'ừ': 'u', 'ứ': 'u', 'ử': 'u', 'ữ': 'u', 'ự': 'u',
        'ỳ': 'y', 'ý': 'y', 'ỷ': 'y', 'ỹ': 'y', 'ỵ': 'y',
        'đ': 'd',
        'À': 'A', 'Á': 'A', 'Ả': 'A', 'Ã': 'A', 'Ạ': 'A',
        'Ă': 'A', 'Ằ': 'A', 'Ắ': 'A', 'Ẳ': 'A', 'Ẵ': 'A', 'Ặ': 'A',
        'Â': 'A', 'Ầ': 'A', 'Ấ': 'A', 'Ẩ': 'A', 'Ẫ': 'A', 'Ậ': 'A',
        'È': 'E', 'É': 'E', 'Ẻ': 'E', 'Ẽ': 'E', 'Ẹ': 'E',
        'Ê': 'E', 'Ề': 'E', 'Ế': 'E', 'Ể': 'E', 'Ễ': 'E', 'Ệ': 'E',
        'Ì': 'I', 'Í': 'I', 'Ỉ': 'I', 'Ĩ': 'I', 'Ị': 'I',
        'Ò': 'O', 'Ó': 'O', 'Ỏ': 'O', 'Õ': 'O', 'Ọ': 'O',
        'Ô': 'O', 'Ồ': 'O', 'Ố': 'O', 'Ổ': 'O', 'Ỗ': 'O', 'Ộ': 'O',
        'Ơ': 'O', 'Ờ': 'O', 'Ớ': 'O', 'Ở': 'O', 'Ỡ': 'O', 'Ợ': 'O',
        'Ù': 'U', 'Ú': 'U', 'Ủ': 'U', 'Ũ': 'U', 'Ụ': 'U',
        'Ư': 'U', 'Ừ': 'U', 'Ứ': 'U', 'Ử': 'U', 'Ữ': 'U', 'Ự': 'U',
        'Ỳ': 'Y', 'Ý': 'Y', 'Ỷ': 'Y', 'Ỹ': 'Y', 'Ỵ': 'Y',
        'Đ': 'D'
    }
    result = ''
    for char in text:
        result += accent_map.get(char, char)
    return result

def generate_vietnamese_email():
    last_name = random.choice(VIETNAMESE_LAST_NAMES)
    first_name = random.choice(VIETNAMESE_FIRST_NAMES)
    
    last_name_no_accent = remove_vietnamese_accents(last_name).lower()
    first_name_no_accent = remove_vietnamese_accents(first_name).lower()
    
    random_number = random.randint(100, 9999)
    
    email = f"{last_name_no_accent}{first_name_no_accent}{random_number}@gmail.com"
    
    return email

def get_fixed_password():
    return random.choice(FIXED_PASSWORDS)

def setup_chrome_driver():
    try:
        chromium_path = subprocess.check_output(['which', 'chromium'], text=True).strip()
    except:
        chromium_path = None
    
    try:
        chromedriver_path = subprocess.check_output(['which', 'chromedriver'], text=True).strip()
    except:
        chromedriver_path = None
    
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--window-size=1920,1080')
    # Random User Agent để tránh bị chặn và giống thật
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ]
    chrome_options.add_argument(f'--user-agent={random.choice(user_agents)}')
    
    if chromium_path:
        chrome_options.binary_location = chromium_path
    
    if chromedriver_path:
        service = Service(executable_path=chromedriver_path)
    else:
        service = Service()
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def register_account(email, password, referral_code=""):
    driver = None
    try:
        print(f"[*] Đang khởi tạo trình duyệt để đăng ký...")
        driver = setup_chrome_driver()
        
        print(f"[*] Đang truy cập trang đăng ký...")
        driver.get("https://app.bumx.vn/register")
        
        wait = WebDriverWait(driver, 20)
        
        # 1. Điền Email
        print(f"[*] Đang điền email: {email}")
        email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='email'], input[name='email'], input[type='email']")))
        email_input.clear()
        email_input.send_keys(email)
        time.sleep(0.5)
        
        # 2. Điền Mật khẩu (2 ô)
        print(f"[*] Đang điền mật khẩu...")
        password_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
        
        if len(password_inputs) >= 2:
            password_inputs[0].clear()
            password_inputs[0].send_keys(password)
            time.sleep(0.2)
            
            password_inputs[1].clear()
            password_inputs[1].send_keys(password)
            time.sleep(0.2)
        else:
            print("(!) Cảnh báo: Không tìm thấy đủ 2 trường mật khẩu!")
            return False
            
        # 3. Điền mã giới thiệu (NẾU CÓ)
        if referral_code and referral_code.strip() != "":
            print(f"[*] Đang điền mã giới thiệu: {referral_code}")
            try:
                ref_input = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='giới thiệu'], input[placeholder*='đại lý']")
                ref_input.clear()
                ref_input.send_keys(referral_code.strip())
                time.sleep(0.5)
            except:
                pass
        
        # 4. Tìm và bấm nút đăng ký (Quét linh hoạt)
        print(f"[*] Đang tìm nút đăng ký...")
        
        submit_btn = None
        # Ưu tiên 1: Button type submit
        try:
            submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        except:
            pass
            
        # Ưu tiên 2: Button chứa text Đăng Ký
        if not submit_btn:
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                if 'ĐĂNG KÝ' in btn.text.strip().upper() or 'REGISTER' in btn.text.strip().upper():
                    submit_btn = btn
                    break
        
        if submit_btn:
            driver.execute_script("arguments[0].click();", submit_btn)
        else:
            print("(!) Không tìm thấy nút đăng ký!")
            return False
        
        print(f"[*] Đang đợi xử lý đăng ký...")
        time.sleep(5) # Đợi server xử lý
        
        # Kiểm tra url hoặc thông báo
        current_url = driver.current_url
        if "login" in current_url.lower() or "dashboard" in current_url.lower() or current_url != "https://app.bumx.vn/register":
            print(f"[OK] Đăng ký thành công!")
            return True
        else:
            # Check text body
            page_text = driver.find_element(By.TAG_NAME, 'body').text
            if "thành công" in page_text.lower() or "success" in page_text.lower():
                print(f"[OK] Đăng ký thành công!")
                return True
            
        print(f"(!) Có thể đăng ký thất bại hoặc web load chậm. Thử tiếp tục...")
        return False # Tạm thời trả về false nếu không chắc chắn, nhưng logic dưới vẫn có thể thử login
                
    except Exception as e:
        print(f"(!) Lỗi khi đăng ký: {str(e)}")
        return False
        
    finally:
        if driver:
            driver.quit()

def save_account_info(email, password, success):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "SUCCESS" if success else "FAIL"
    
    with open("registered_accounts.txt", "a", encoding="utf-8") as f:
        f.write(f"{timestamp} | {email} | {password} | {status}\n")

# --- PHẦN LOGIN & LẤY DỮ LIỆU API CHUẨN XÁC ---

def login_and_get_data(email, password):
    driver = None
    try:
        print(f"\n>> [Login] Bắt đầu đăng nhập lại để lấy Token & Code chuẩn...")
        driver = setup_chrome_driver()
        driver.get("https://app.bumx.vn/login")
        
        wait = WebDriverWait(driver, 15)
        
        # 1. Login
        try:
            email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='email'], input[name='email']")))
            email_input.send_keys(email)
            
            pass_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
            pass_input.send_keys(password)
            
            time.sleep(1)
            
            # Click Login
            login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            driver.execute_script("arguments[0].click();", login_btn)
        except Exception as e:
            print(f"(!) Lỗi thao tác form login: {e}")
            return

        print("[*] Đang đợi chuyển hướng vào Dashboard...")
        # Đợi URL đổi sang dashboard hoặc root
        try:
            wait.until(lambda d: "login" not in d.current_url)
        except:
            print("(!) Cảnh báo: URL chưa thay đổi, nhưng sẽ cố gắng quét data...")

        # 2. QUAN TRỌNG: Chờ LocalStorage có dữ liệu
        print("[*] Đang quét LocalStorage để tìm Token & Code...")
        auth_token = None
        app_code = None
        
        # Thử quét liên tục trong 10 giây
        for i in range(10):
            ls_data = driver.execute_script("return JSON.stringify(window.localStorage);")
            ls_json = json.loads(ls_data)
            
            # Tìm Token (Authorization)
            if not auth_token:
                if 'token' in ls_json: auth_token = ls_json['token'].strip('"')
                elif 'accessToken' in ls_json: auth_token = ls_json['accessToken'].strip('"')
                elif 'auth' in ls_json: auth_token = ls_json['auth'].strip('"')

            # Tìm Code (code)
            if not app_code:
                if 'code' in ls_json: app_code = ls_json['code'].strip('"')
            
            if auth_token and app_code:
                break # Đã tìm thấy đủ
            time.sleep(1)
            
        # Fallback tìm code trong cookie nếu LS không có
        if not app_code:
            cookies = driver.get_cookies()
            for c in cookies:
                if c['name'] == 'code':
                    app_code = c['value']

        # 3. Tạo định dạng Curl chuẩn như Note
        current_ua = driver.execute_script("return navigator.userAgent;")
        
        # Xử lý format Token: Note.txt dùng token trần (raw), không có chữ Bearer trong value
        # Nhưng để an toàn ta kiểm tra xem API yêu cầu gì. Dựa vào note, nó là chuỗi raw.
        # Nếu token lấy được đã có "Bearer " ở đầu thì giữ nguyên, không thì để nguyên raw.
        final_token = auth_token if auth_token else "KHONG_TIM_THAY_TOKEN"
        final_code = app_code if app_code else "KHONG_TIM_THAY_CODE"
        
        # Xây dựng lệnh cURL
        curl_cmd = f"""curl 'https://api-v2.bumx.vn/api/poster/count-poster' \\
  -X 'POST' \\
  -H 'Authorization: {final_token}' \\
  -H 'Content-Type: application/json' \\
  -H 'code: {final_code}' \\
  -H 'User-Agent: {current_ua}' \\
  -H 'Origin: https://app.bumx.vn' \\
  -H 'Referer: https://app.bumx.vn/'"""

        print(f"\n{'-'*20} KẾT QUẢ DATA {email} {'-'*20}")
        print(curl_cmd)
        print(f"{'-'*60}\n")
        
        save_api_data(email, curl_cmd)
        
    except Exception as e:
        print(f"(!) Lỗi khi login lấy data: {str(e)}")
    finally:
        if driver:
            driver.quit()

def save_api_data(email, data_content):
    filename = "account_data_api.txt"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"\n{'#'*20} ACCOUNT: {email} {'#'*20}\n")
        f.write(f"TIME: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"{data_content}\n")
        f.write(f"{'#'*60}\n")
    print(f"[File] Đã lưu dữ liệu chuẩn vào: {filename}")

def main():
    print("="*60)
    print("      TOOL AUTO REG & GET TOKEN BUMX.VN (FIXED)")
    print("="*60)
    
    # Sử dụng cấu hình mặc định để tránh lỗi EOF
    user_referral_code = REFERRAL_CODE_DEFAULT
    print(f"-> Mã giới thiệu đang dùng: '{user_referral_code}'")
    
    # Chạy 2 lần như yêu cầu
    for i in range(2):
        print(f"\n>>> [TIẾN TRÌNH {i + 1}/2] <<<")
        
        email = generate_vietnamese_email()
        password = get_fixed_password()
        
        print(f"Email: {email}")
        print(f"Pass : {password}")
        
        # 1. Đăng ký
        is_registered = register_account(email, password, user_referral_code)
        save_account_info(email, password, is_registered)
        
        # 2. Login lấy data nếu đăng ký thành công (hoặc cứ thử login để check)
        # Lưu ý: Đôi khi web báo lỗi nhưng reg vẫn ăn, nên ta cứ thử login
        time.sleep(3) # Nghỉ xíu để DB cập nhật
        login_and_get_data(email, password)
        
        print("-" * 60)
        if i == 0:
            print("Nghỉ 5s...")
            time.sleep(5)

    print("\nHOÀN THÀNH TOÀN BỘ.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSTOP.")
