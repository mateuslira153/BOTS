import pyautogui
from time import sleep


contador = 0
with open(r"C:\Users\mateus.sousa\Documents\GitHub\BOTS\PIRAMIDE\ips.csv", "r") as arquivo:
    for linha in arquivo:
        LINHA1 = linha.split(";")[0]

        contador += 1
        print(f"🔄 Processando produto {contador}: {LINHA1}")
        # click Codigo
        pyautogui.doubleClick(94, 290, duration=0.5)
        pyautogui.press("delete")
        # copia preenche campo
        pyautogui.write(LINHA1)
        # click OK
        pyautogui.click(1215, 854, duration=0.5)
        #click no erro de produto não encontrado
        pyautogui.click(1107,595, duration=0.5)
        # Seleciona produto
        pyautogui.click(285, 519, duration=0.5)
        # click desativar
        pyautogui.click(435, 852, duration=0.5)
        # clicar em Sim
        pyautogui.click(1010, 603, duration=0.5)

        # Ok caso tenha erro
        pyautogui.click(1110, 623, duration=0.5)

        #Ok
        pyautogui.click(1032,594, duration=0.5)
print(f"\n✅ Finalizado! Total de produtos desativados: {contador}")