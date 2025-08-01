"""

# for elem in div_class:
#     if elem.get_attribute('href') in elem:
#         print(elem.get_attribute('href'))
        
"""

import undetected_chromedriver as uc
from selenium.webdriver.common.keys import Keys
import time

driver = uc.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")

input_text = driver.find_element('tag name', 'textarea')
input_text.send_keys('internacional')
input_text.send_keys(Keys.ENTER)

time.sleep(1)

div = driver.find_elements('class name', 'yuRUbf') # Encontra cada elemento dessa classe que está acima da tag <a> com o href

soma = 0

for elem in div: # Para cada elemento da classe na página
    link = elem.find_element('tag name', 'a').get_attribute('href') 
    # Pega cada elemento da classe 'yuRUbf' e encontra o href de cada elemento que tem a tag <a> dentro da classe
    soma += 1
    print(f'Link {soma}: {link}')

        
print(f'{soma} links encontrados')

driver.quit()

