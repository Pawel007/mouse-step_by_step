@echo off
:: Przejdź do folderu, w którym znajduje się ten plik
cd /d "%~dp0"

:: Aktywuj wirtualne środowisko
call venv\Scripts\activate

:: Uruchom program
python step_by_step.py

:: Jeśli program zostanie przerwany, nie zamykaj okna od razu (żeby widzieć błędy)
pause