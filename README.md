

# U2-Net 圖片去背 Streamlit 應用程式

這是一個使用 Streamlit 打造的簡易 Web 應用程式，可以讓使用者上傳圖片，並利用 U2-Net 模型快速地去除背景。

## 功能
- 透過瀏覽器上傳圖片 (JPG, PNG)。
- 自動化去除圖片背景。
- 即時預覽原始圖片與去背後的結果。
- 提供一鍵下載去背後的圖片 (PNG 格式)。

## 檔案結構
```
.
├── u2net.onnx         # U2-Net 模型檔案
├── app.py             # Streamlit 應用程式主要程式碼
├── requirements.txt   # Python 相依套件列表
└── README.md          # 本說明檔案
```

## 安裝與啟動教學

請遵循以下步驟來設定並在您的本機環境執行此應用程式。

### 1. 前置準備
請先確保您的電腦已安裝 [Python 3.8](https://www.python.org/downloads/) 或更高版本。

### 2. 下載模型檔案
在開始之前，您必須先下載 U2-Net 模型檔案。請點擊下方連結，並將下載的 `u2net.onnx` 檔案儲存到與 `app.py` 相同的專案根目錄下。

- **模型下載連結:** [u2net.onnx](https://github.com/xuebinqin/U-2-Net/releases/download/1.0/u2net.onnx)

### 3. 建立並啟用虛擬環境 (venv)
為了保持專案環境的乾淨，強烈建議使用虛擬環境。

**在 macOS / Linux 上:** 
```bash
# 建立一個名為 venv 的虛擬環境
python3 -m venv venv

# 啟用虛擬環境
source venv/bin/activate
```

**在 Windows 上:** 
```bash
# 建立一個名為 venv 的虛擬環境
python -m venv venv

# 啟用虛擬環境
.\venv\Scripts\activate
```
啟用後，您會在終端機的提示字元前看到 `(venv)` 字樣。

### 4. 安裝相依套件
啟用虛擬環境後，使用 `pip` 來安裝 `requirements.txt` 中列出的所有必要套件。

```bash
pip install -r requirements.txt
```

### 5. 啟動應用程式
完成以上步驟後，您可以執行以下指令來啟動 Streamlit 應用程式：

```bash
streamlit run app.py
```

執行成功後，您的終端機將會顯示一個本地網址 (通常是 `http://localhost:8501`)。請在瀏覽器中開啟此網址，即可開始使用。

### 6. 停止應用程式
若要停止應用程式，直接在終端機中按下 `Ctrl + C` 即可。
