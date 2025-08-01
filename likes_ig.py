import undetected_chromedriver as uc
from selenium.webdriver.common.keys import Keys
import time
import pyautogui
from selenium.webdriver.support.ui import WebDriverWait  
from selenium.webdriver.support import expected_conditions as EC  
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By




driver = uc.Chrome()
driver.get("https://www.instagram.com/")

driver.maximize_window()

# input_text = driver.find_elements('class name', '_aa4b')

# for elem in input_text:
#     if elem.get_attribute('aria-label') == 'Telefone, nome de usuário ou email':
#         wait = WebDriverWait(driver, 10)grusninienavist   10maninho

#         wait.until(EC.element_to_be_clickable(elem))
#         elem.click()
#     else:
#         continue
time.sleep(5)
pyautogui.click(x=1214, y=345)



pyautogui.write('grusninienavist')
pyautogui.press('tab')
pyautogui.write('10maninho')
pyautogui.press('enter')

time.sleep(10)

pyautogui.click(x=123, y=325)
time.sleep(2)
pyautogui.write('boneirasinara')

time.sleep(3)
pyautogui.click(x=335, y=355)

time.sleep(5)

photo = driver.find_element('class name', '_aagw')
photo.click()

time.sleep(1)
time.sleep(2)

actions = ActionChains(driver)

# <svg aria-label="Curtir" class="x1lliihq x1n2onr6 x1cp0k07" fill="currentColor" height="16" role="img" viewBox="0 0 24 24" width="16"><title>Curtir</title><path d="M16.792 3.904A4.989 4.989 0 0 1 21.5 9.122c0 3.072-2.652 4.959-5.197 7.222-2.512 2.243-3.865 3.469-4.303 3.752-.477-.309-2.143-1.823-4.303-3.752C5.141 14.072 2.5 12.167 2.5 9.122a4.989 4.989 0 0 1 4.708-5.218 4.21 4.21 0 0 1 3.675 1.941c.84 1.175.98 1.763 1.12 1.763s.278-.588 1.11-1.766a4.17 4.17 0 0 1 3.679-1.938m0-2a6.04 6.04 0 0 0-4.797 2.127 6.052 6.052 0 0 0-4.787-2.127A6.985 6.985 0 0 0 .5 9.122c0 3.61 2.55 5.827 5.015 7.97.283.246.569.494.853.747l1.027.918a44.998 44.998 0 0 0 3.518 3.018 2 2 0 0 0 2.174 0 45.263 45.263 0 0 0 3.626-3.115l.922-.824c.293-.26.59-.519.885-.774 2.334-2.025 4.98-4.32 4.98-7.94a6.985 6.985 0 0 0-6.708-7.218Z"></path></svg>
# <svg aria-label="Curtir" class="x1lliihq x1n2onr6 xyb1xck" fill="currentColor" height="24" role="img" viewBox="0 0 24 24" width="24"><title>Curtir</title><path d="M16.792 3.904A4.989 4.989 0 0 1 21.5 9.122c0 3.072-2.652 4.959-5.197 7.222-2.512 2.243-3.865 3.469-4.303 3.752-.477-.309-2.143-1.823-4.303-3.752C5.141 14.072 2.5 12.167 2.5 9.122a4.989 4.989 0 0 1 4.708-5.218 4.21 4.21 0 0 1 3.675 1.941c.84 1.175.98 1.763 1.12 1.763s.278-.588 1.11-1.766a4.17 4.17 0 0 1 3.679-1.938m0-2a6.04 6.04 0 0 0-4.797 2.127 6.052 6.052 0 0 0-4.787-2.127A6.985 6.985 0 0 0 .5 9.122c0 3.61 2.55 5.827 5.015 7.97.283.246.569.494.853.747l1.027.918a44.998 44.998 0 0 0 3.518 3.018 2 2 0 0 0 2.174 0 45.263 45.263 0 0 0 3.626-3.115l.922-.824c.293-.26.59-.519.885-.774 2.334-2.025 4.98-4.32 4.98-7.94a6.985 6.985 0 0 0-6.708-7.218Z"></path></svg>

# like = driver.find_element('class name', 'xyb1xck')
forward = driver.find_element('class name', 'x175jnsf')        

for i in range(71):
    try:
        botoes = driver.find_elements('tag name', 'svg') # Dá refresh na lista de botões a cada loop
        # É necessário dar refresh na lista de botões a cada loop porque os botões são atualizados a cada loop
        time.sleep(0.5)
        for svg in botoes:
            try:
                if svg.get_attribute('aria-label') == 'Curtir' and svg.get_attribute('width') == '24':
                    # espera = WebDriverWait(driver, 10)
                    # espera.until(EC.element_to_be_clickable(svg))
                    actions.move_to_element(svg).click().perform()
                    break
            except StaleElementReferenceException:
                continue

        for elem in botoes:
            try:
                if elem.get_attribute('aria-label') == 'Avançar':
                    actions.move_to_element(elem).click().perform()
                    break # Para o loop porque o botão de avançar não existe mais
            except StaleElementReferenceException:
                continue   
    except Exception as e:
        print(f"An error occurred: {e}")
        continue

time.sleep(5)

driver.quit()
