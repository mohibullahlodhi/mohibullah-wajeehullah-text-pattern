# CUDA Pattern Detection Web UI

## Folder Structure

```
textdetection/
├── pattern_detection.cu        (CUDA Source Code)
├── pattern_detection.exe       (Compiled Executable - generated during compilation)
├── app.py                      (Flask Backend)
├── requirements.txt            (Python Dependencies)
├── templates/
│   └── index.html             (Web UI)
└── static/
    └── style.css              (Styling)
```

---

## Installation and Setup Steps

### **Step 1: Install CUDA Toolkit**
- Download from: https://developer.nvidia.com/cuda-downloads
- Install on Windows with NVIDIA GPU support

### **Step 2: Compile CUDA Code**

Run this command in PowerShell:

```powershell
cd e:\textdetection
nvcc -o pattern_detection.exe pattern_detection.cu
```

If you encounter errors:
- Open "Developer Command Prompt for Visual Studio" from Start menu
- Then run the compilation command

After successful compilation, `pattern_detection.exe` file will be created ✅

### **Step 3: Install Python Requirements**

```powershell
pip install -r requirements.txt
```

### **Step 4: Start the Flask App**

```powershell
python app.py
```

Output:
```
* Running on http://127.0.0.1:5000
```

### **Step 5: Open in Browser**

- Navigate to: http://127.0.0.1:5000
- Enter your text
- Enter the word to search for
- Click "Start Search" button
- View results! 🎉

---

## Troubleshooting

### Problem: "CUDA executable not found"
**Solution:** Compile using nvcc command first

### Problem: "NVIDIA GPU not available"
**Solution:** Use Google Colab with T4 GPU, or install RTX/GTX GPU locally

### Problem: "Flask port 5000 already in use"
**Solution:** Change the port in app.py (5001, 5002, etc.)

---

## Features

✅ GPU-accelerated pattern detection
✅ Real-time results
✅ Clean web interface
✅ Error handling
✅ Multiple pattern matching
✅ Position tracking

---

## Notes

- If text is very long, processing time may increase
- CUDA GPU is required (CPU version not available)
- Works on both Windows and Linux

---

Happy Searching! 🚀
