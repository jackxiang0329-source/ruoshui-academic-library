@echo off
cd /d "%~dp0"
for /l %%i in (1,1,3) do (
  xelatex -interaction=nonstopmode -halt-on-error main.tex
  if errorlevel 1 exit /b 1
)
