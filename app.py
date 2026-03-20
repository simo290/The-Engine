import os
import random
import time
from flask import Flask, request, jsonify
from flask_cors import CORS
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

app = Flask(__name__)
CORS(app) # باش يقبل الطلبات من الموقع ديالك في GitHub

# دالة لتشغيل الأوتوماسيون
def run_instagram_logic(username, password):
    options = uc.ChromeOptions()
    options.add_argument('--headless') # ضروري باش يخدم في السيرفر بلا واجهة
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    driver = uc.Chrome(options=options)
    
    try:
        driver.get('https://www.instagram.com/accounts/login/')
        
        # الانتظار حتى يبان فورم الدخول
        wait = WebDriverWait(driver, 20)
        user_input = wait.until(EC.presence_of_element_located((By.NAME, 'username')))
        
        # محاكاة الكتابة البشرية (بطيئة)
        for char in username:
            user_input.send_keys(char)
            time.sleep(random.uniform(0.1, 0.3))
            
        pass_input = driver.find_element(By.NAME, 'password')
        for char in password:
            pass_input.send_keys(char)
            time.sleep(random.uniform(0.1, 0.3))
            
        driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # هنا تقدر تزيد "Random Scroll" أو "Like"
        time.sleep(random.randint(5, 10))
        
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False
    finally:
        driver.quit()

@app.route('/execute', methods=['POST'])
def execute():
    data = request.json
    secret_code = data.get("code")
    
    # التأكد من الكود السري اللي درنا في React
    if secret_code == "MY_SECRET_2026":
        # هنا تقدر تدير معلومات الحساب ديالك (أو تصيفطهم من الـ Frontend)
        success = run_instagram_logic("YOUR_INSTA_USER", "YOUR_INSTA_PASS")
        
        if success:
            return jsonify({"status": "success", "log": "Action completed safely."})
        else:
            return jsonify({"status": "error", "log": "Execution failed."})
    
    return jsonify({"status": "forbidden"}), 403

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
