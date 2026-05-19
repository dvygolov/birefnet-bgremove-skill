@echo off
setlocal

set "SCRIPT_DIR=%~dp0"
set "PYTHON_EXE="

if not "%BGREMOVE_PYTHON%"=="" (
  set "PYTHON_EXE=%BGREMOVE_PYTHON%"
)

if "%PYTHON_EXE%"=="" (
  where py >nul 2>nul
  if not errorlevel 1 set "PYTHON_EXE=py -3"
)

if "%PYTHON_EXE%"=="" (
  where python >nul 2>nul
  if not errorlevel 1 set "PYTHON_EXE=python"
)

if "%PYTHON_EXE%"=="" (
  echo Could not find Python. Set BGREMOVE_PYTHON or install Python.
  exit /b 1
)

call %PYTHON_EXE% "%SCRIPT_DIR%bgremove.py" %*
exit /b %ERRORLEVEL%
