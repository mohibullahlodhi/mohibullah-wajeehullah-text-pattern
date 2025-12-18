@echo off
echo Compiling CUDA Pattern Detection...
echo.

REM Check if nvcc exists
where nvcc >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: NVIDIA CUDA Toolkit not found!
    echo.
    echo Please install CUDA Toolkit from: https://developer.nvidia.com/cuda-downloads
    echo.
    pause
    exit /b 1
)

REM Compile CUDA code
echo Compiling pattern_detection.cu...
nvcc -o pattern_detection.exe pattern_detection.cu

if %ERRORLEVEL% EQU 0 (
    echo.
    echo SUCCESS! pattern_detection.exe created
    echo.
    pause
) else (
    echo.
    echo ERROR during compilation!
    echo.
    pause
    exit /b 1
)
