"""

import time
import pyautogui 

pyautogui.PAUSE = 0.5
pyautogui.press('win')
time.sleep(1)
pyautogui.write('chrome')
pyautogui.press('enter')

time.sleep(3)

pyautogui.write('https://x.com/SCInternacional')
pyautogui.press('enter')
while True:
    pyautogui.scroll(-200)
    time.sleep(1.5)
    pyautogui.moveTo(x=888, y=419)
    pyautogui.click()
    time.sleep(1)
"""
import time 
import undetected_chromedriver as uc
import pyautogui
from selenium.common.exceptions import StaleElementReferenceException


pyautogui.PAUSE = 0.5

driver = uc.Chrome()
driver.get("https://x.com/SCInternacional")

driver.maximize_window()
time.sleep(5)
pyautogui.moveTo(x=1493, y=250, duration=0.5)
pyautogui.click()
time.sleep(5)
pyautogui.write('ellikyon@gmail.com')
pyautogui.press('enter')
time.sleep(5)
pyautogui.write('10Maninho!')
pyautogui.press('enter')
time.sleep(40)
# while True:
#     driver.execute_script('window.scrollBy(0, 50);')



# Pensei que iria só funcionar caso estivesse o botão de like aparecendo na tela pro usuário
# Na verdade precisa aparecer na tela pro browser
# comment = div_class.find_element('class name', 'r-4qtqp9')
# g_tag = comment.find_element('tag name', 'g')
# lista = []

liked_tweets = 0
for i in range(1000): 
    # Loop criado para que haja sempre uma mudança de elementos na variável 'botao' para poder dar like nesses elementos
    # Ou seja, o browser pega todos os elementos correspondentes e clica neles depois de sair do loop ele dá scroll
    # E volta para o loop, pega todos os elementos novamente e clica neles, e assim por diante
    if liked_tweets == 100: # Aqui pedimos quantos tweets queremos que ele dê like
        break
    else:
        try:
            botao = driver.find_elements('class name', 'css-175oi2r')
            for elem in botao: # Para cada elemento com a classe css-175oi2r presente na página
                try:
                    if elem.get_attribute("data-testid") == "like": # Se o elemento possuir o atributo data-testid com o valor like
                        elem.click() # Clica no elemento
                        liked_tweets += 1 # Incrementa o contador de likes
                        time.sleep(0.5)
                except StaleElementReferenceException: # Caso o elemento não exista mais, o loop continua
                    continue 
        except StaleElementReferenceException:
            continue 
        driver.execute_script('window.scrollBy(0, 500);') # Dá scroll de 500px a cada loop
        time.sleep(0.5) 

# Antes de mudar o código para um loop, ele dava no like nos mesmos elementos e dava erro

time.sleep(10)
print(liked_tweets)
driver.quit()


# print(lista)
# print(len(lista))

# height = driver.get_window_size().get("height") # RETORNANDO A ALTURA
# print(height)
# <button aria-label="831 Curtidas. Curtida" role="button" class="css-175oi2r r-1777fci r-bt1l66 r-bztko3 r-lrvibr r-1loqt21 r-1ny4l3l" data-testid="like" type="button"><div dir="ltr" class="css-146c3p1 r-bcqeeo r-1ttztb7 r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-1awozwy r-6koalj r-1h0z5md r-o7ynqc r-clp7b1 r-3s2u2q" style="color: rgb(113, 118, 123);"><div class="css-175oi2r r-xoduu5"><div class="css-175oi2r r-xoduu5 r-1p0dtai r-1d2f490 r-u8s1d r-zchlnj r-ipm5af r-1niwhzg r-sdzlij r-xf4iuw r-o7ynqc r-6416eg r-1ny4l3l"></div><svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-1xvli5t r-1hdv0qi"><g><path d="M16.697 5.5c-1.222-.06-2.679.51-3.89 2.16l-.805 1.09-.806-1.09C9.984 6.01 8.526 5.44 7.304 5.5c-1.243.07-2.349.78-2.91 1.91-.552 1.12-.633 2.78.479 4.82 1.074 1.97 3.257 4.27 7.129 6.61 3.87-2.34 6.052-4.64 7.126-6.61 1.111-2.04 1.03-3.7.477-4.82-.561-1.13-1.666-1.84-2.908-1.91zm4.187 7.69c-1.351 2.48-4.001 5.12-8.379 7.67l-.503.3-.504-.3c-4.379-2.55-7.029-5.19-8.382-7.67-1.36-2.5-1.41-4.86-.514-6.67.887-1.79 2.647-2.91 4.601-3.01 1.651-.09 3.368.56 4.798 2.01 1.429-1.45 3.146-2.1 4.796-2.01 1.954.1 3.714 1.22 4.601 3.01.896 1.81.846 4.17-.514 6.67z"></path></g></svg></div><div class="css-175oi2r r-xoduu5 r-1udh08x"><span data-testid="app-text-transition-container" style="transform: translate3d(0px, 0px, 0px); transition-property: transform; transition-duration: 0.3s;"><span class="css-1jxf684 r-1ttztb7 r-qvutc0 r-poiln3 r-n6v787 r-1cwl3u0 r-1k6nrdp r-n7gxbd"><span class="css-1jxf684 r-bcqeeo r-1ttztb7 r-qvutc0 r-poiln3">831</span></span></span></div></div></button>
# <svg viewBox="0 0 24 24" aria-hidden="true" class="r-4qtqp9 r-yyyyoo r-dnmrzs r-bnwqim r-lrvibr r-m6rgpd r-1xvli5t r-1hdv0qi"><g><path d="M16.697 5.5c-1.222-.06-2.679.51-3.89 2.16l-.805 1.09-.806-1.09C9.984 6.01 8.526 5.44 7.304 5.5c-1.243.07-2.349.78-2.91 1.91-.552 1.12-.633 2.78.479 4.82 1.074 1.97 3.257 4.27 7.129 6.61 3.87-2.34 6.052-4.64 7.126-6.61 1.111-2.04 1.03-3.7.477-4.82-.561-1.13-1.666-1.84-2.908-1.91zm4.187 7.69c-1.351 2.48-4.001 5.12-8.379 7.67l-.503.3-.504-.3c-4.379-2.55-7.029-5.19-8.382-7.67-1.36-2.5-1.41-4.86-.514-6.67.887-1.79 2.647-2.91 4.601-3.01 1.651-.09 3.368.56 4.798 2.01 1.429-1.45 3.146-2.1 4.796-2.01 1.954.1 3.714 1.22 4.601 3.01.896 1.81.846 4.17-.514 6.67z"></path></g></svg>

# css-175oi2r r-xoduu5