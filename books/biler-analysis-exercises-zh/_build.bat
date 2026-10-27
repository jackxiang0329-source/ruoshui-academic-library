@echo off
setlocal
chcp 65001 >nul
set XELATEX="C:\soft\MiKTeX\miktex\bin\x64\xelatex.exe"
set MAIN=数学分析习题集【Piotr Biler】.tex

%XELATEX% -interaction=nonstopmode "%MAIN%" > pass1.log 2>&1
%XELATEX% -interaction=nonstopmode "%MAIN%" > pass2.log 2>&1

if errorlevel 1 (
  echo BUILD FAILED
  exit /b 1
)

echo === pass2 missing chars ===
findstr /C:"Missing character" pass2.log | findstr /V "There is no"
echo === end missing chars ===

echo === pass2 errors ===
findstr /R "^! " pass2.log
echo === end errors ===

echo DONE
endlocal
