from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
import requests
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Ollama configuration
OLLAMA_BASE_URL = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'llama2')

def get_llm_response(prompt, task_type):
    """Get response from Ollama API"""
    try:
        system_prompt = get_system_prompt(task_type)
        full_prompt = f"{system_prompt}\n\nUser: {prompt}\nAssistant:"
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "max_tokens": 1000
                }
            },
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get('response', 'Không có phản hồi từ mô hình')
        else:
            return f"❌ Lỗi Ollama API: HTTP {response.status_code}\n\n🔧 Kiểm tra:\n1. Ollama có đang chạy không: ollama serve\n2. Mô hình đã được tải chưa: ollama pull {OLLAMA_MODEL}\n3. URL có đúng không: {OLLAMA_BASE_URL}"
            
    except requests.exceptions.ConnectionError:
        return "❌ Lỗi: Không thể kết nối đến Ollama.\n\n🔧 Cách khắc phục:\n1. Cài đặt Ollama: https://ollama.ai\n2. Chạy Ollama: ollama serve\n3. Tải mô hình: ollama pull llama2\n4. Kiểm tra URL trong file .env"
    except requests.exceptions.Timeout:
        return "❌ Lỗi: Timeout - Mô hình xử lý quá lâu.\n\n🔧 Cách khắc phục:\n1. Thử mô hình nhỏ hơn: ollama pull tinyllama\n2. Giảm độ dài văn bản đầu vào\n3. Kiểm tra tài nguyên máy tính"
    except Exception as e:
        return f"❌ Lỗi Ollama: {str(e)}\n\n🔧 Kiểm tra:\n1. Ollama có đang chạy không\n2. Mô hình có sẵn không\n3. Kết nối mạng ổn định"

def get_system_prompt(task_type):
    """Get system prompt based on task type"""
    prompts = {
        'summarize': 'Bạn là một trợ lý AI chuyên tóm tắt văn bản. Hãy tóm tắt văn bản được cung cấp một cách ngắn gọn và súc tích, giữ lại những thông tin quan trọng nhất.',
        'translate_french': 'Bạn là một trợ lý AI chuyên dịch thuật. Hãy dịch văn bản được cung cấp sang tiếng Pháp một cách chính xác và tự nhiên.',
        'explain_simple': 'Bạn là một trợ lý AI chuyên giải thích các khái niệm phức tạp một cách đơn giản. Hãy giải thích văn bản được cung cấp như thể bạn đang nói chuyện với một đứa trẻ 5 tuổi, sử dụng ngôn ngữ đơn giản và ví dụ dễ hiểu.',
        'extract_keywords': 'Bạn là một trợ lý AI chuyên trích xuất từ khóa. Hãy đọc văn bản được cung cấp và trích xuất các từ khóa quan trọng nhất, liệt kê chúng theo thứ tự ưu tiên.',
        'generate_python': 'Bạn là một trợ lý AI chuyên lập trình Python. Hãy tạo mã Python dựa trên yêu cầu được mô tả. Đảm bảo mã được viết rõ ràng, có comment và có thể chạy được.'
    }
    return prompts.get(task_type, 'Bạn là một trợ lý AI hữu ích.')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_text():
    try:
        data = request.get_json()
        text = data.get('text', '')
        task_type = data.get('task_type', '')
        
        if not text.strip():
            return jsonify({'error': 'Văn bản không được để trống'}), 400
        
        if not task_type:
            return jsonify({'error': 'Loại tác vụ không được để trống'}), 400
        
        # Get LLM response
        result = get_llm_response(text, task_type)
        
        return jsonify({
            'success': True,
            'result': result,
            'task_type': task_type
        })
        
    except Exception as e:
        return jsonify({'error': f'Lỗi xử lý: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
