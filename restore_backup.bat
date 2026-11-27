@echo off
setlocal
title Restore Backup Original - Ghostbusters (2009)

net session >nul 2>&1
if %errorLevel% neq 0 (
    echo Meminta izin Administrator untuk mengembalikan file asli game...
    powershell -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
    exit /b
)

set "GAME_DIR=C:\Program Files (x86)\R.G. Mechanics\Ghostbusters - The Video Game"

echo ==============================================================
echo   RESTORE FILE ORIGINAL - GHOSTBUSTERS (2009)
echo ==============================================================
echo.

if exist "%GAME_DIR%\LANGUAGE.POD.orig_backup" (
    echo Mengembalikan LANGUAGE.POD asli...
    copy /Y "%GAME_DIR%\LANGUAGE.POD.orig_backup" "%GAME_DIR%\LANGUAGE.POD" >nul
) else (
    echo Tidak ditemukan LANGUAGE.POD.orig_backup ^(game masih original^).
)

if exist "%GAME_DIR%\COMMON.POD.orig_backup" (
    echo Mengembalikan COMMON.POD asli...
    copy /Y "%GAME_DIR%\COMMON.POD.orig_backup" "%GAME_DIR%\COMMON.POD" >nul
) else (
    echo Tidak ditemukan COMMON.POD.orig_backup ^(COMMON.POD masih original^).
)

echo.
echo [SELESAI] File game telah dikembalikan ke versi bahasa Inggris asli.
echo.
pause
