import pyautogui
import time
import sys

# ⏱️ Tempo pra você abrir e focar o terminal do psql
print("Abra o terminal do Zabbix e coloque o cursor dentro. Começará em 5 segundos...")
time.sleep(5)

# 🔁 Repetir 10 vezes: seta pra cima + enter
for i in range(150):
    pyautogui.press('up')      # seta pra cima
    pyautogui.press('enter')   # enter
    print(f"Comando {i+1} enviado!")

    # Contagem regressiva antes do próximo comando
    for t in range(35, 0, -1):   # 32 segundos de espera
        sys.stdout.write(f"\rPróximo comando em {t} segundos...")
        sys.stdout.flush()
        time.sleep(1)
    print()  # nova linha após contagem


print("✅ Todos os comandos foram enviados!")
