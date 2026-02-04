from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class RegisterWeb:
    def __init__(self):
        self.options = webdriver.ChromeOptions()
        # 필요시 self.options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(
            service=Service( r"C:\Users\ssari\Downloads\chromedriver-win64\chromedriver.exe"),  
            options=self.options
        )
        self.driver.implicitly_wait(10)
    def access_web(self):
        """수강신청 웹사이트 접근 및 로그인"""
        self.driver.get('https://sugang.knu.ac.kr/login.knu')
        self.driver.set_window_size(1200, 1000)

        try:
            self.driver.find_element(By.CSS_SELECTOR, '#stdno').send_keys('#####')  # 학번
            self.driver.find_element(By.CSS_SELECTOR, '#userId').send_keys('#####')  # ID
            self.driver.find_element(By.CSS_SELECTOR, '#pssrd').send_keys('!###')  # PWD
            self.driver.find_element(By.CSS_SELECTOR, '#btn_login').click()
            time.sleep(1)
        except Exception as e:
            print(f"로그인 중 오류 발생: {e}")

    def click_btn(self, i):
        """수강 신청 버튼 클릭 및 Alert 처리"""
        try:
            self.driver.implicitly_wait(0)
            print(f"{i}번째 과목 신청 시도")
            self.driver.find_element(
                By.CSS_SELECTOR, f'#grid01 > tr:nth-child({i}) > td:nth-child(2) > a'
            ).click()

            # Alert 창이 뜨는지 확인 후 처리
            WebDriverWait(self.driver, 3).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            print(f"Alert Text: {alert.text}")
            alert.accept()

        except Exception as e:
            print(f"클릭 중 오류 발생: {e}")

    def sugang(self, i):
        """수강 가능 여부 확인 후 신청"""
        try:
            # 수강 신청 탭 클릭
            WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, '#tabs2'))
            ).click()
            time.sleep(0.2)

            # 현재 신청 가능 인원 확인
            m = self.driver.find_element(
                By.CSS_SELECTOR, f'#grid01 > tr:nth-child({i}) > td:nth-child(11)'
            ).text

            c = self.driver.find_element(
                By.CSS_SELECTOR, f'#grid01 > tr:nth-child({i}) > td:nth-child(12)'
            ).text

            print(f"{i}번째 과목 정원 확인 - 최대: {m}, 현재: {c}")

            # 정원이 가득 찼다면 새로고침, 아니라면 신청
            if m == c:
                self.driver.refresh()
            else:
                self.click_btn(i)

        except Exception as e:
            print(f"오류 발생: {e}")
            self.handle_alerts()
            self.driver.refresh()

    def handle_alerts(self):
        """예상치 못한 Alert 창을 닫음"""
        try:
            WebDriverWait(self.driver, 2).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            print(f"Unexpected Alert: {alert.text}")
            alert.accept()
        except:
            pass  # Alert이 없으면 무시

    def log_out(self):
        """로그아웃"""
        try:
            self.driver.find_element(
                By.CSS_SELECTOR, '#header > div.top-sub > div > div > div > ul > li:nth-child(4) > a'
            ).click()
        except Exception as e:
            print(f"로그아웃 중 오류 발생: {e}")


if __name__ == "__main__":
    reg = RegisterWeb()

    while True:
        start = time.time()
        reg.access_web()
        print('로그인 완료')

        while True:
            for i in range(1, 3):  # 1번째, 2번째 과목 확인
                reg.sugang(i)

            finish = time.time()
            if finish - start > 1000:
                print('로그아웃 실행')
                reg.log_out()
                break
