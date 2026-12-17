@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo   COMPILADOR - SIS206 SEMANA 15
echo ================================================

where py >nul 2>nul
if errorlevel 1 (
  echo ERROR: No se encontro Python. Instala Python 3.11 o 3.12 y marca Add Python to PATH.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto error
)

call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
if errorlevel 1 goto error
python -m pip install -r requirements.txt
if errorlevel 1 goto error

python -m PyInstaller --noconfirm --clean --windowed --onedir --name SIS206_Semana15 ^
  --add-data "alembic.ini;." ^
  --add-data "migrations;migrations" ^
  --add-data "test_semana15.py;." ^
  --collect-all pytest ^
  interfaz_s15.py
if errorlevel 1 goto error

echo.
echo COMPILACION TERMINADA.
echo Ejecutable: dist\SIS206_Semana15\SIS206_Semana15.exe
echo Copia o mueve toda la carpeta SIS206_Semana15, no solo el EXE.
pause
exit /b 0

:error
echo.
echo ERROR DURANTE LA COMPILACION. Revisa el mensaje anterior.
pause
exit /b 1
