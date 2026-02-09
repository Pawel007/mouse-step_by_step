import pyautogui
import time

# Zabezpieczenie: szybki ruch myszy w lewy górny róg wyłącza program
pyautogui.FAILSAFE = True

print("---------------------------------------")
print(">>> PROGRAM AKTYWNY <<<")
print("Kursor będzie się poruszał co 30 sekund.")
print("Aby zakończyć: zamknij to okno lub naciśnij Ctrl+C.")
print("---------------------------------------")

try:
    while True:
        # Pobranie aktualnej godziny dla pewności, że program działa
        teraz = time.strftime("%H:%M:%S", time.localtime())
        
        # Ruch kursora
        pyautogui.moveRel(5, 5, duration=0.2)
        pyautogui.moveRel(-5, -5, duration=0.2)
        
        print(f"[{teraz}] Wykonano ruch kontrolny.")
        
        # Oczekiwanie
        time.sleep(30)
except KeyboardInterrupt:
    print("\nProgram został zatrzymany.")