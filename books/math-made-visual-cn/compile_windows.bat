@echo off
cd /d "%~dp0"
for /L %%i in (1,1,3) do xelatex -interaction=nonstopmode -halt-on-error main_round8_only.tex || exit /b 1
for /L %%i in (1,1,3) do xelatex -interaction=nonstopmode -halt-on-error main.tex || exit /b 1
echo Finished.
