@echo off
title Space Invaders (Pygame venv)
cd /d "%~dp0Space-Invaders-Pygame-master"
call .venv\Scripts\activate.bat
python main.py
call deactivate
pause
