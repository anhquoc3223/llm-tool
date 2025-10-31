# Hướng dẫn cài đặt Ollama cho Windows

## 🚀 Cài đặt Ollama

### Cách 1: Tải từ website (Khuyến nghị)
1. Truy cập: https://ollama.ai
2. Nhấn "Download for Windows"
3. Chạy file installer
4. Khởi động lại máy tính

### Cách 2: Sử dụng winget
```powershell
winget install Ollama.Ollama
```

### Cách 3: Sử dụng Chocolatey
```powershell
choco install ollama
```

## 🔧 Khởi động Ollama

### Bước 1: Khởi động Ollama service
```bash
ollama serve
```

### Bước 2: Tải mô hình (trong terminal mới)
```bash
# Mô hình nhỏ (nhanh, ít RAM)
ollama pull tinyllama

# Mô hình trung bình
ollama pull llama2

# Mô hình lớn (chất lượng cao)
ollama pull llama2:13b
```

## 📋 Danh sách mô hình khuyến nghị

### Cho máy yếu (4GB RAM):
- `tinyllama` - 1.1GB
- `phi` - 2.7GB

### Cho máy trung bình (8GB RAM):
- `llama2` - 3.8GB
- `mistral` - 4.1GB
- `codellama` - 3.8GB

### Cho máy mạnh (16GB+ RAM):
- `llama2:13b` - 7.3GB
- `mistral:7b` - 4.1GB
- `codellama:13b` - 7.3GB

## ⚙️ Cấu hình ứng dụng

### Bước 1: Cập nhật file .env
```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

### Bước 2: Chạy ứng dụng
```bash
python app.py
```

## 🔍 Kiểm tra Ollama hoạt động

### Kiểm tra service:
```bash
curl http://localhost:11434/api/tags
```

### Test mô hình:
```bash
ollama run llama2 "Hello, how are you?"
```

## 🐛 Xử lý lỗi thường gặp

### Lỗi "Connection refused":
- Kiểm tra Ollama có đang chạy: `ollama serve`
- Kiểm tra port 11434 có bị chặn không

### Lỗi "Model not found":
- Tải mô hình: `ollama pull llama2`
- Kiểm tra mô hình có sẵn: `ollama list`

### Lỗi "Out of memory":
- Sử dụng mô hình nhỏ hơn: `ollama pull tinyllama`
- Đóng các ứng dụng khác để giải phóng RAM

### Lỗi "Timeout":
- Tăng timeout trong code
- Sử dụng mô hình nhanh hơn
- Kiểm tra tài nguyên CPU

## 💡 Mẹo tối ưu

### Tăng tốc độ:
1. Sử dụng GPU nếu có
2. Chọn mô hình phù hợp với RAM
3. Đóng ứng dụng không cần thiết

### Tiết kiệm RAM:
1. Sử dụng mô hình nhỏ
2. Giảm max_tokens
3. Chạy Ollama với ít mô hình

### Cải thiện chất lượng:
1. Sử dụng mô hình lớn hơn
2. Tăng temperature
3. Cải thiện prompt
