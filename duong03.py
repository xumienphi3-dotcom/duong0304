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
        print(f"Đã tìm thấy Chromium tại: {chromium_path}")
    except:
        chromium_path = None
        print("Cảnh báo: Không tìm thấy Chromium, sẽ dùng mặc định")
    
    try:
        chromedriver_path = subprocess.check_output(['which', 'chromedriver'], text=True).strip()
        print(f"Đã tìm thấy ChromeDriver tại: {chromedriver_path}")
    except:
        chromedriver_path = None
        print("Cảnh báo: Không tìm thấy ChromeDriver")
    
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--disable-software-rasterizer')
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    if chromium_path:
        chrome_options.binary_location = chromium_path
    
    print("Đang khởi tạo ChromeDriver service...")
    if chromedriver_path:
        service = Service(executable_path=chromedriver_path)
    else:
        service = Service()
    
    print("Đang khởi tạo Chrome driver...")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    print("Chrome driver đã được khởi tạo thành công!")
    
    return driver

def register_account(email, password, referral_code=""):
    driver = None
    try:
        print(f"Đang khởi tạo trình duyệt để đăng ký...")
        driver = setup_chrome_driver()
        
        print(f"Đang truy cập trang đăng ký...")
        driver.get("https://app.bumx.vn/register")
        
        wait = WebDriverWait(driver, 20)
        
        print(f"Đang đợi form đăng ký xuất hiện...")
        time.sleep(3)
        
        # 1. Điền Email
        print(f"Đang điền email: {email}")
        email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='email']")))
        email_input.clear()
        email_input.send_keys(email)
        time.sleep(1)
        
        # 2. Điền Mật khẩu (2 ô)
        print(f"Đang điền mật khẩu...")
        password_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
        
        if len(password_inputs) >= 2:
            password_inputs[0].clear()
            password_inputs[0].send_keys(password)
            time.sleep(1)
            
            print(f"Đang điền xác nhận mật khẩu...")
            password_inputs[1].clear()
            password_inputs[1].send_keys(password)
            time.sleep(1)
        else:
            print("Cảnh báo: Không tìm thấy đủ 2 trường mật khẩu!")
            return False
            
        # 3. Điền mã giới thiệu (NẾU CÓ)
        if referral_code and referral_code.strip() != "":
            print(f"Đang điền mã giới thiệu: {referral_code}")
            try:
                ref_input = driver.find_element(By.CSS_SELECTOR, "input[placeholder*='giới thiệu'], input[placeholder*='đại lý']")
                ref_input.clear()
                ref_input.send_keys(referral_code.strip())
                time.sleep(1)
            except Exception as e_ref:
                print(f"Lưu ý: Không tìm thấy ô nhập mã giới thiệu hoặc có lỗi: {str(e_ref)}")
        else:
            print("Không có mã giới thiệu, bỏ qua bước này.")
        
        # 4. Tìm và bấm nút đăng ký
        print(f"Đang tìm nút đăng ký...")
        
        buttons = driver.find_elements(By.TAG_NAME, "button")
        register_button = None
        for btn in buttons:
            btn_text = btn.text.strip().upper()
            if 'ĐĂNG KÝ' in btn_text or 'DANG KY' in btn_text:
                register_button = btn
                break
        
        if not register_button:
            try:
                register_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
            except:
                pass
        
        if not register_button:
            try:
                register_button = driver.find_element(By.XPATH, "//button[contains(@class, 'register') or contains(@class, 'submit')]")
            except:
                pass
        
        if not register_button:
            print("Không tìm thấy nút đăng ký!")
            return False
        
        print(f"Đang nhấn nút đăng ký...")
        driver.execute_script("arguments[0].click();", register_button)
        
        print(f"Đang đợi kết quả đăng ký...")
        time.sleep(5)
        
        current_url = driver.current_url
        print(f"URL hiện tại: {current_url}")
        
        if "login" in current_url.lower() or "dashboard" in current_url.lower() or current_url != "https://app.bumx.vn/register":
            print(f"✓ Đăng ký thành công!")
            return True
        else:
            page_text = driver.find_element(By.TAG_NAME, 'body').text
            if "thành công" in page_text.lower() or "success" in page_text.lower():
                print(f"✓ Đăng ký thành công!")
                return True
            else:
                print(f"⚠ Có thể đăng ký thất bại.")
                return False
                
    except Exception as e:
        print(f"✗ Lỗi khi đăng ký: {str(e)}")
        return False
        
    finally:
        if driver:
            print(f"Đang đóng trình duyệt đăng ký...")
            driver.quit()

def save_account_info(email, password, success):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "THÀNH CÔNG" if success else "THẤT BẠI"
    
    with open("registered_accounts.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"Thời gian: {timestamp}\n")
        f.write(f"Email: {email}\n")
        f.write(f"Mật khẩu: {password}\n")
        f.write(f"Trạng thái: {status}\n")
        f.write(f"{'='*60}\n")
    
    print(f"\nĐã lưu thông tin cơ bản vào file: registered_accounts.txt")

# --- PHẦN MỚI: LOGIN VÀ LẤY DỮ LIỆU API ---

def login_and_get_data(email, password):
    driver = None
    try:
        print(f"\n>> Bắt đầu quy trình Login để lấy dữ liệu API...")
        driver = setup_chrome_driver()
        
        print(f"Đang truy cập trang đăng nhập: https://app.bumx.vn/login")
        driver.get("https://app.bumx.vn/login")
        
        wait = WebDriverWait(driver, 20)
        
        # 1. Điền Email
        print(f"Đang điền email đăng nhập...")
        email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder*='email'], input[name='email']")))
        email_input.clear()
        email_input.send_keys(email)
        time.sleep(1)
        
        # 2. Điền Password
        print(f"Đang điền mật khẩu đăng nhập...")
        pass_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        pass_input.clear()
        pass_input.send_keys(password)
        time.sleep(1)
        
        # 3. Click Login
        print(f"Đang nhấn nút đăng nhập...")
        login_btn = None
        try:
            login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        except:
            buttons = driver.find_elements(By.TAG_NAME, "button")
            for btn in buttons:
                if "nhập" in btn.text.lower() or "login" in btn.text.lower():
                    login_btn = btn
                    break
        
        if login_btn:
            driver.execute_script("arguments[0].click();", login_btn)
        else:
            print("Không tìm thấy nút đăng nhập!")
            return
            
        # 4. Đợi Login thành công (Đợi URL thay đổi hoặc chờ dashboard)
        print("Đang đợi chuyển hướng vào Dashboard...")
        time.sleep(5)
        # Chờ lâu hơn chút để API call hoàn tất và lưu token vào storage
        time.sleep(5) 
        
        current_url = driver.current_url
        print(f"URL sau khi login: {current_url}")
        
        # 5. Lấy dữ liệu từ LocalStorage (Token, Code...)
        print("Đang trích xuất dữ liệu API từ LocalStorage...")
        
        # Lấy toàn bộ LocalStorage
        local_storage_data = driver.execute_script("return JSON.stringify(window.localStorage);")
        ls_json = json.loads(local_storage_data)
        
        # Cố gắng tìm Token và Code
        # Các key thường gặp: 'token', 'accessToken', 'auth', 'persist:root', 'code'
        
        auth_token = ""
        app_code = ""
        
        # Logic tìm Token (Authorization)
        if 'token' in ls_json:
            auth_token = ls_json['token'].strip('"')
        elif 'accessToken' in ls_json:
            auth_token = ls_json['accessToken'].strip('"')
        elif 'auth' in ls_json:
             auth_token = ls_json['auth'].strip('"')
        
        # Logic tìm Code (Header 'code' trong file note)
        if 'code' in ls_json:
            app_code = ls_json['code'].strip('"')
        
        # Nếu chưa tìm thấy code, thử tìm trong cookies
        if not app_code:
            cookies = driver.get_cookies()
            for cookie in cookies:
                if cookie['name'] == 'code':
                    app_code = cookie['value']
        
        # Format dữ liệu đầu ra dạng cURL headers
        output_data = []
        output_data.append(f"EMAIL: {email}")
        output_data.append(f"PASSWORD: {password}")
        output_data.append("-" * 30)
        output_data.append("DỮ LIỆU HEADERS (Dùng cho Tool/API):")
        
        header_str = ""
        if auth_token:
            # Token thường có dạng 'Bearer ...' nếu chưa có thì thêm vào
            bearer_token = auth_token if auth_token.startswith("Bearer") else f"Bearer {auth_token}"
            header_str += f"-H 'Authorization: {bearer_token}' \\\n"
        else:
            header_str += f"# CẢNH BÁO: Không tìm thấy Token Authorization trong LocalStorage\n"

        if app_code:
            header_str += f"-H 'code: {app_code}' \\\n"
        
        # Thêm các header giả lập trình duyệt
        header_str += f"-H 'User-Agent: {driver.execute_script('return navigator.userAgent;')}'"
        
        output_data.append(header_str)
        output_data.append("-" * 30)
        output_data.append("FULL LOCALSTORAGE (Dự phòng):")
        output_data.append(str(ls_json))
        
        # Lưu vào file
        save_api_data(email, output_data)
        
    except Exception as e:
        print(f"✗ Lỗi khi đăng nhập lấy data: {str(e)}")
        # Chụp ảnh màn hình lỗi
        try:
            driver.save_screenshot(f"error_login_{email}.png")
        except:
            pass
    finally:
        if driver:
            driver.quit()

def save_api_data(email, data_lines):
    filename = "account_data_api.txt"
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"\n{'#'*60}\n")
        f.write(f"DATA TÀI KHOẢN: {email}\n")
        f.write(f"THỜI GIAN: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        for line in data_lines:
            f.write(f"{line}\n")
        f.write(f"{'#'*60}\n")
    print(f"✓ Đã lưu dữ liệu API vào file: {filename}")

def main():
    print("="*60)
    print("      CÔNG CỤ TỰ ĐỘNG ĐĂNG KÝ & LẤY TOKEN BUMX.VN")
    print("            (Sẽ chạy 2 lần và tự động dừng)")
    print("="*60)
    
    # Nhập mã giới thiệu
    print("\n--- CẤU HÌNH ---")
    user_referral_code = input("Vui lòng nhập MÃ GIỚI THIỆU (nhấn Enter nếu không có): ").strip()
    if user_referral_code:
        print(f"-> Đã ghi nhận mã giới thiệu: {user_referral_code}")
    else:
        print("-> Không sử dụng mã giới thiệu.")
    print("-" * 60)
    
    # Vòng lặp chạy 2 lần
    for i in range(2):
        print(f"\n--- Bắt đầu quy trình tài khoản {i + 1}/2 ---")
        
        email = generate_vietnamese_email()
        password = get_fixed_password()
        
        print(f"Email: {email}")
        print(f"Mật khẩu: {password}\n")
        
        # 1. Đăng ký
        success = register_account(email, password, user_referral_code)
        save_account_info(email, password, success)
        
        # 2. Nếu đăng ký thành công -> Login để lấy Token/Data
        if success:
            print(f"✓ Đăng ký thành công. Đang chuyển sang bước Login lấy data...")
            # Nghỉ xíu để server kịp xử lý dữ liệu đăng ký
            time.sleep(2)
            login_and_get_data(email, password)
        else:
            print(f"⚠ Đăng ký thất bại, bỏ qua bước Login.")
        
        print("-" * 60)
        
        # Nghỉ giữa các lần chạy
        if i == 0:
            print("\nNghỉ 5 giây trước khi thực hiện tài khoản tiếp theo...\n")
            time.sleep(5)

    print("\nĐÃ HOÀN THÀNH TOÀN BỘ QUY TRÌNH. TẠM BIỆT!")
    print("="*60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nĐã nhận lệnh dừng (Ctrl+C). Đang dọn dẹp và thoát...")
