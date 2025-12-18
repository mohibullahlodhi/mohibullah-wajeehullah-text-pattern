# CUDA Pattern Detection - Compilation Guide

## Requirements
- **NVIDIA GPU** (GeForce RTX, Tesla, Quadro, etc.)
- **CUDA Toolkit** installed on your system

## Installation Steps

### 1. Install CUDA Toolkit
Download from: https://developer.nvidia.com/cuda-downloads

Select:
- OS: Windows
- Architecture: x86_64
- Version: 12.x (or latest)
- Installer: exe (local)

### 2. Compile CUDA Code
Run the batch file in the project directory:
```bash
compile_cuda.bat
```

Or manually compile:
```bash
nvcc -o pattern_detection.exe pattern_detection.cu
```

### 3. Verify Compilation
After successful compilation, you should see `pattern_detection.exe` in the folder.

### 4. Run Flask App
```bash
python app.py
```

Open: http://127.0.0.1:5000

## Troubleshooting

### "nvcc not found"
- CUDA Toolkit is not installed or not in PATH
- Restart computer after CUDA installation
- Check: `where nvcc` in command prompt

### "GPU not detected"
- Ensure NVIDIA GPU drivers are installed
- Check Device Manager for GPU

### Compilation Errors
- Update GPU drivers
- Reinstall CUDA Toolkit
- Check Visual Studio Build Tools are installed

## Features
✅ GPU-accelerated pattern search
✅ Case-sensitive matching
✅ Large text support (up to 100KB)
✅ Real-time results display
