@echo off
chcp 65001 >nul
for /L %%i in (1,1,3) do (
  xelatex -interaction=nonstopmode -halt-on-error main.tex
)
for /L %%i in (1,1,3) do (
  xelatex -interaction=nonstopmode -halt-on-error main_round7_only.tex
)
