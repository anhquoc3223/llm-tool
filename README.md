# Công cụ LLM Đa năng

Ứng dụng web một trang sử dụng Ollama (mô hình LLM miễn phí) để xử lý văn bản với nhiều chức năng khác nhau.

## Tính năng

- **Tóm tắt**: Tóm tắt văn bản dài thành nội dung ngắn gọn
- **Dịch sang tiếng Pháp**: Dịch văn bản sang tiếng Pháp
- **Giải thích đơn giản**: Giải thích các khái niệm phức tạp một cách dễ hiểu
- **Trích xuất từ khóa**: Tìm và liệt kê các từ khóa quan trọng
- **Tạo mã Python**: Tạo mã Python dựa trên mô tả

## Cài đặt

### 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 2. Cài đặt Ollama

**Windows:**
```bash
# Tải Ollama từ https://ollama.ai
# Hoặc chạy lệnh PowerShell:
winget install Ollama.Ollama
```

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### 3. Cấu hình Ollama

Sao chép file `env.example` thành `.env`:

```bash
cp env.example .env
```

Chạy Ollama và tải mô hình:

```bash
# Khởi động Ollama
ollama serve

# Trong terminal khác, tải mô hình
ollama pull llama2
# Hoặc mô hình nhỏ hơn cho máy yếu:
ollama pull tinyllama
```

### 4. Chạy ứng dụng

```bash
python app.py
```

Truy cập http://localhost:5000 để sử dụng ứng dụng.

## Cấu hình Ollama

### Mô hình có sẵn:

**Mô hình nhỏ (nhanh, ít RAM):**
- `tinyllama` - 1.1GB
- `phi` - 2.7GB  
- `gemma:2b` - 1.6GB

**Mô hình trung bình:**
- `llama2` - 3.8GB
- `mistral` - 4.1GB
- `codellama` - 3.8GB

**Mô hình lớn (chất lượng cao):**
- `llama2:13b` - 7.3GB
- `mistral:7b` - 4.1GB

### Cách thay đổi mô hình:

1. Sửa file `.env`:
```env
OLLAMA_MODEL=tinyllama  # Thay đổi tên mô hình
```

2. Tải mô hình mới:
```bash
ollama pull tinyllama
```

### ⚠️ Lưu ý:
- **Miễn phí hoàn toàn** - không cần API key
- **Chạy local** - dữ liệu không gửi ra ngoài
- **Cần RAM** - mô hình càng lớn cần RAM càng nhiều
- **Tốc độ** - phụ thuộc vào CPU/GPU của máy

## Sử dụng

1. Nhập văn bản vào ô text
2. Chọn chức năng muốn sử dụng
3. Nhấn nút tương ứng để xử lý
4. Xem kết quả trong phần output

## Phím tắt

- `Ctrl + Enter`: Xử lý với chức năng đầu tiên
- `Escape`: Xóa tất cả

## Cấu trúc dự án

```
llm-tool/
├── app.py              # Backend Flask
├── requirements.txt    # Dependencies
├── .env               # Environment variables
├── templates/
│   └── index.html      # Frontend HTML
├── static/
│   ├── style.css       # CSS styling
│   └── script.js       # JavaScript
└── README.md          # Documentation
```
