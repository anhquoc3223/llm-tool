// DOM elements
const textInput = document.getElementById('textInput');
const outputContent = document.getElementById('outputContent');
const loading = document.getElementById('loading');
const clearBtn = document.getElementById('clearBtn');
const taskButtons = document.querySelectorAll('.task-btn');

// Task button click handler
taskButtons.forEach(button => {
    button.addEventListener('click', async () => {
        const taskType = button.dataset.task;
        const text = textInput.value.trim();
        
        if (!text) {
            showError('Vui lòng nhập văn bản trước khi xử lý!');
            return;
        }
        
        // Show loading state
        showLoading();
        
        try {
            const response = await fetch('/process', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    text: text,
                    task_type: taskType
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                showResult(data.result, taskType);
            } else {
                showError(data.error || 'Có lỗi xảy ra khi xử lý văn bản');
            }
        } catch (error) {
            showError('Lỗi kết nối: ' + error.message);
        } finally {
            hideLoading();
        }
    });
});

// Clear button handler
clearBtn.addEventListener('click', () => {
    textInput.value = '';
    showPlaceholder();
});

// Show loading state
function showLoading() {
    loading.style.display = 'flex';
    outputContent.innerHTML = '';
}

// Hide loading state
function hideLoading() {
    loading.style.display = 'none';
}

// Show result
function showResult(result, taskType) {
    const taskNames = {
        'summarize': 'Tóm tắt',
        'translate_french': 'Dịch sang tiếng Pháp',
        'explain_simple': 'Giải thích đơn giản',
        'extract_keywords': 'Trích xuất từ khóa',
        'generate_python': 'Tạo mã Python'
    };
    
    outputContent.innerHTML = `
        <div class="result-content">
            <div style="margin-bottom: 15px; padding: 10px; background: #e3f2fd; border-radius: 8px; border-left: 4px solid #2196f3;">
                <strong>Chức năng:</strong> ${taskNames[taskType] || taskType}
            </div>
            <div style="white-space: pre-wrap; line-height: 1.6;">
                ${result}
            </div>
        </div>
    `;
}

// Show error
function showError(message) {
    outputContent.innerHTML = `
        <div class="result-content" style="color: #e74c3c; text-align: center;">
            <i class="fas fa-exclamation-triangle" style="font-size: 2rem; margin-bottom: 10px;"></i>
            <p>${message}</p>
        </div>
    `;
}

// Show placeholder
function showPlaceholder() {
    outputContent.innerHTML = `
        <div class="placeholder">
            <i class="fas fa-arrow-up"></i>
            <p>Chọn một chức năng để bắt đầu xử lý văn bản</p>
        </div>
    `;
}

// Auto-resize textarea
textInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = this.scrollHeight + 'px';
});

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl+Enter to process with first available task
    if (e.ctrlKey && e.key === 'Enter') {
        if (textInput.value.trim() && taskButtons.length > 0) {
            taskButtons[0].click();
        }
    }
    
    // Escape to clear
    if (e.key === 'Escape') {
        clearBtn.click();
    }
});

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // Focus on text input
    textInput.focus();
    
    // Add some sample text for demo
    if (!textInput.value) {
        textInput.placeholder = 'Ví dụ: "Trí tuệ nhân tạo (AI) là một lĩnh vực khoa học máy tính tập trung vào việc tạo ra các hệ thống có thể thực hiện các tác vụ thường đòi hỏi trí thông minh của con người..."';
    }
});
