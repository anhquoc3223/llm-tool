# Hướng dẫn giải quyết lỗi OpenAI API Billing

## ❌ Lỗi: "You exceeded your current quota"

### 🔍 Nguyên nhân:
- Bạn đã sử dụng hết hạn mức miễn phí ($5/tháng)
- Hoặc chưa thêm phương thức thanh toán

### 🔧 Cách khắc phục:

#### 1. Kiểm tra tài khoản OpenAI
- Truy cập: https://platform.openai.com/account/billing
- Đăng nhập vào tài khoản OpenAI của bạn
- Kiểm tra phần "Usage" để xem đã sử dụng bao nhiêu

#### 2. Thêm phương thức thanh toán
- Vào: https://platform.openai.com/account/billing
- Nhấn "Add payment method"
- Thêm thẻ tín dụng/ghi nợ
- Thiết lập spending limit (giới hạn chi tiêu)

#### 3. Nạp tiền vào tài khoản
- Vào phần "Billing" 
- Nhấn "Add funds"
- Chọn số tiền muốn nạp (tối thiểu $5)
- Xác nhận thanh toán

### 💡 Lưu ý quan trọng:

#### Tài khoản miễn phí:
- **Hạn mức**: $5/tháng
- **Thời gian**: 3 tháng đầu
- **Sau đó**: Cần thêm payment method

#### Chi phí sử dụng:
- **GPT-3.5-turbo**: ~$0.002/1K tokens
- **1 request tóm tắt**: ~$0.01-0.05
- **$5 có thể**: ~100-500 requests

#### Cách tiết kiệm:
1. **Giảm max_tokens** trong code
2. **Tối ưu prompt** ngắn gọn hơn
3. **Sử dụng model rẻ hơn** (text-davinci-003)

### 🆘 Nếu không muốn trả phí:

#### Sử dụng mô hình miễn phí khác:
1. **Hugging Face Transformers** (local)
2. **Ollama** với mô hình miễn phí
3. **Google Colab** với GPU miễn phí

#### Cấu hình Ollama (thay thế):
```bash
# Cài đặt Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Tải mô hình miễn phí
ollama pull llama2
ollama pull mistral

# Cập nhật .env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
```

### 📞 Hỗ trợ:
- **OpenAI Support**: https://help.openai.com/
- **Documentation**: https://platform.openai.com/docs
- **Community**: https://community.openai.com/

