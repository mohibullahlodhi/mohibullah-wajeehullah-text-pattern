# Google Colab GPU Setup Guide

## Problem
Your laptop doesn't have a GPU, but you need GPU acceleration for CUDA pattern detection.

## Solution
Use **Google Colab** (free GPU access) + **ngrok** (tunnel) + **Local Flask app**

## Setup Steps

### Step 1: Get ngrok Token
1. Go to: https://dashboard.ngrok.com/auth/your-authtoken
2. Sign up (free) if needed
3. Copy your auth token

### Step 2: Open Google Colab
1. Go to: https://colab.research.google.com
2. Upload or create new notebook: **CUDA_Pattern_Detection_Colab.ipynb** (included in this project)
3. Go to **Runtime** → **Change runtime type** → Select **GPU**

### Step 3: Run Colab Notebook
Run all cells in order:
1. ✅ Check GPU
2. ✅ Create CUDA Program
3. ✅ Compile CUDA Code
4. ✅ Install Dependencies
5. ✅ Setup ngrok (paste your token here)
6. ✅ Start API Server
7. ✅ Keep notebook running

After running all cells, **copy the ngrok URL** (looks like: `https://xxxx-xx-xxx-xxx-xx.ngrok.io`)

### Step 4: Configure Local Flask App

**Option A: Using Environment Variable (Recommended)**
```bash
set COLAB_GPU_URL=https://your-ngrok-url
python app.py
```

**Option B: Edit app.py**
```python
COLAB_GPU_URL = 'https://your-ngrok-url'  # Replace with your ngrok URL
```

### Step 5: Run Local Flask App
```bash
python app.py
```

Open: http://127.0.0.1:5000

### Step 6: Test
1. Enter text in the form
2. Enter word to search
3. Click "Start Search"
4. Results will use Colab GPU!

## Troubleshooting

### "Cannot connect to Colab"
- Is the Colab notebook still running?
- Is the ngrok URL correct?
- Check firewall settings

### "Colab GPU not detected"
- Make sure you selected **GPU** in runtime settings
- Check: Runtime → Device Info (should show GPU)

### "ngrok connection timeout"
- Restart the Colab notebook
- Get a new ngrok URL
- Update COLAB_GPU_URL

## Architecture

```
Your Laptop                    Google Colab
┌──────────────┐              ┌──────────────────┐
│  Flask App   │──ngrok───→   │ CUDA Pattern Det │
│ (localhost)  │  tunnel      │  + GPU (T4/P100) │
└──────────────┘    ↑         └──────────────────┘
                    │
              Returns results
```

## Performance Notes
- **First request**: ~3-5 seconds (includes GPU compilation)
- **Subsequent requests**: ~0.5-2 seconds
- Works with large texts (up to 100KB on Colab)
- Case-sensitive matching supported

## Important
- **Keep Colab notebook running** while using Flask app
- Colab session times out after 30 mins of inactivity
- Free Colab includes GPU (Tesla T4 or P100)
