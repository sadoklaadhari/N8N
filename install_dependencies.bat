@echo off
REM Installation des dépendances pour Teams Keeper
REM Auteur: TIMSOFT Société

echo =====================================================
echo Teams Keeper - Installation des dépendances
echo =====================================================
echo.

REM Vérifier que Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ ERREUR: Python n'est pas installé ou n'est pas dans le PATH
    echo.
    echo Installer Python depuis: https://www.python.org/downloads/
    echo Assurez-vous de cocher "Add Python to PATH" lors de l'installation
    pause
    exit /b 1
)

echo ✅ Python trouvé:
python --version
echo.

echo ⏳ Installation des dépendances REQUISES...
echo.

REM Dépendances requises
pip install --upgrade pip
pip install pyautogui psutil

if errorlevel 1 (
    echo ❌ Erreur lors de l'installation des dépendances requises
    pause
    exit /b 1
)

echo.
echo ✅ Dépendances requises installées avec succès!
echo.

REM Dépendances optionnelles
echo Voulez-vous installer les dépendances OPTIONNELLES?
echo   - requests (pour API Teams)
echo   - discord.py (pour notifications Discord)
echo   - slack-sdk (pour notifications Slack)
echo.
set /p optional="Installer? (o/n): "

if /i "%optional%"=="o" (
    echo.
    echo ⏳ Installation des dépendances optionnelles...
    pip install requests discord.py slack-sdk
    echo ✅ Dépendances optionnelles installées!
) else (
    echo ✓ Installation optionnelle ignorée
)

echo.
echo =====================================================
echo ✅ Installation terminée!
echo =====================================================
echo.
echo Pour démarrer Teams Keeper:
echo   python teams_keeper.py
echo.
echo Pour voir les options:
echo   python teams_keeper.py --help
echo.
pause
