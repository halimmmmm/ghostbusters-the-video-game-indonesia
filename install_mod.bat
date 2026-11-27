@echo off
setlocal
title Installer Mod Subtitle Indonesia - Ghostbusters (2009)

:: Cek hak akses Administrator (karena game ada di C:\Program Files (x86))
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo Meminta izin Administrator untuk menyalin file mod ke folder game...
    powershell -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

cd /d "%~dp0"
set "GAME_DIR=C:\Program Files (x86)\R.G. Mechanics\Ghostbusters - The Video Game"
set "BUILD_DIR=%~dp0build"

echo ==============================================================
echo   INSTALLER MOD SUBTITLE INDONESIA - GHOSTBUSTERS (2009)
echo ==============================================================
echo.

if not exist "%BUILD_DIR%\LANGUAGE.POD" (
    echo [ERROR] File build\LANGUAGE.POD belum ada! Jalankan build_mod.py dulu.
    pause
    exit /b 1
)

:: Backup otomatis file asli (hanya dibuat sekali agar file original 100%% aman)
if not exist "%GAME_DIR%\LANGUAGE.POD.orig_backup" (
    echo [BACKUP] Menyimpan backup asli LANGUAGE.POD.orig_backup ...
    copy /Y "%GAME_DIR%\LANGUAGE.POD" "%GAME_DIR%\LANGUAGE.POD.orig_backup" >nul
)

echo [INSTALL] Memasang LANGUAGE.POD ke folder game ...
copy /Y "%BUILD_DIR%\LANGUAGE.POD" "%GAME_DIR%\LANGUAGE.POD" >nul

if exist "%BUILD_DIR%\COMMON.POD" (
    if not exist "%GAME_DIR%\COMMON.POD.orig_backup" (
        echo [BACKUP] Menyimpan backup asli COMMON.POD.orig_backup ^(322 MB, mohon tunggu sebentar^)...
        copy /Y "%GAME_DIR%\COMMON.POD" "%GAME_DIR%\COMMON.POD.orig_backup" >nul
    )
    echo [INSTALL] Memasang COMMON.POD ^(subtitle video cutscene^) ke folder game ...
    copy /Y "%BUILD_DIR%\COMMON.POD" "%GAME_DIR%\COMMON.POD" >nul
)

echo.
echo [SUKSES] Mod Subtitle Bahasa Indonesia berhasil dipasang!
echo Pastikan fitur Subtitles sudah di-ON-kan di menu Options -^> Gameplay di dalam game.
echo.
pause
