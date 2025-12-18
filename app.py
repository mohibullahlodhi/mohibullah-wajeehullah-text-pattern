from flask import Flask, render_template, request, jsonify
import subprocess
import os
import sys
import requests

app = Flask(__name__)

# GPU Configuration
EXECUTABLE_PATH = os.path.join(os.path.dirname(__file__), "pattern_detection.exe")
COLAB_GPU_URL = 'https://unvanishing-yuko-nonorthodox.ngrok-free.dev'  # Your Colab ngrok URL

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    try:
        data = request.json
        text = data.get('text', '')
        word = data.get('word', '')
        case_sensitive = data.get('caseSensitive', False)
        
        print(f"\n🔍 Search Request:")
        print(f"   Text: {text[:50]}..." if len(text) > 50 else f"   Text: {text}")
        print(f"   Word: {word}")
        print(f"   Case Sensitive: {case_sensitive}")
        
        if not text or not word:
            return jsonify({'error': 'Please enter both text and word!'}), 400
        
        # Try Colab GPU first
        if COLAB_GPU_URL:
            return search_with_colab_gpu(text, word, case_sensitive)
        # Fall back to local GPU if available
        elif os.path.exists(EXECUTABLE_PATH):
            return search_with_local_gpu(text, word, case_sensitive)
        else:
            return jsonify({'error': 'No GPU available. Set COLAB_GPU_URL environment variable or compile CUDA locally.'}), 500
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({'error': f'Error: {str(e)}'}), 500

def search_with_colab_gpu(text, word, case_sensitive):
    """Send search request to Google Colab GPU"""
    try:
        print(f"\n>>> Sending to Colab: text={text[:30]}... word={word}")
        response = requests.post(
            f'{COLAB_GPU_URL}/search',
            json={'text': text, 'word': word, 'caseSensitive': case_sensitive},
            timeout=60
        )
        
        print(f">>> Colab response status: {response.status_code}")
        result = response.json()
        print(f">>> Colab response: {result}")
        
        if response.status_code == 200:
            return jsonify({
                'success': True,
                'count': result.get('count', 0),
                'found': result.get('found', False),
                'results': result.get('results', []),
                'gpu': True,
                'platform': 'Colab'
            })
        else:
            return jsonify({'error': f'Colab error: {response.text}'}), 500
    
    except requests.exceptions.ConnectionError as e:
        print(f">>> Connection error: {str(e)[:100]}")
        return jsonify({'error': 'Cannot connect to Colab. Is ngrok URL correct and is the notebook running?'}), 500
    except requests.exceptions.Timeout:
        print(f">>> Request timeout")
        return jsonify({'error': 'Colab GPU request timeout'}), 500
    except Exception as e:
        print(f">>> Exception: {str(e)[:100]}")
        return jsonify({'error': f'Colab connection error: {str(e)}'}), 500

def search_with_local_gpu(text, word, case_sensitive):
    """Use local CUDA GPU"""
    try:
        process = subprocess.Popen(
            [EXECUTABLE_PATH],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        stdout, stderr = process.communicate(input=f"{text}\n{word}\n", timeout=30)
        
        if process.returncode != 0:
            return jsonify({'error': f'GPU Processing Error: {stderr}'}), 500
        
        results = []
        count = 0
        
        for line in stdout.split('\n'):
            if 'Match' in line and 'position' in line:
                results.append(line.strip())
            elif 'Total Occurrences:' in line:
                try:
                    count = int(line.split(':')[1].strip())
                except:
                    pass
        
        return jsonify({
            'success': True,
            'count': count,
            'found': count > 0,
            'results': results,
            'gpu': True,
            'platform': 'Local GPU'
        })
    
    except subprocess.TimeoutExpired:
        return jsonify({'error': 'GPU Processing timeout'}), 500
    except Exception as e:
        return jsonify({'error': f'GPU Error: {str(e)}'}), 500

@app.route('/config', methods=['GET'])
def config():
    """Get current GPU configuration"""
    return jsonify({
        'colab_url': COLAB_GPU_URL if COLAB_GPU_URL else 'Not set',
        'local_gpu': os.path.exists(EXECUTABLE_PATH),
        'platform': 'Colab' if COLAB_GPU_URL else ('Local' if os.path.exists(EXECUTABLE_PATH) else 'None')
    })

if __name__ == '__main__':
    print("🚀 Starting CUDA Pattern Detection Server...")
    print("Open http://127.0.0.1:5000 in your browser")
    print(f"\nGPU Configuration:")
    print(f"  Colab GPU URL: {COLAB_GPU_URL if COLAB_GPU_URL else 'Not set (set COLAB_GPU_URL env var)'}")
    print(f"  Local GPU: {os.path.exists(EXECUTABLE_PATH)}")
    app.run(debug=True, host='127.0.0.1', port=5000)
