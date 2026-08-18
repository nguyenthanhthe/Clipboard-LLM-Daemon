# Clipboard-LLM-Daemon

A stealthy, high-performance background daemon that intercepts clipboard events and automatically infers source code using local Large Language Models (Llama.cpp / Qwen). Designed for zero-footprint operation, it operates entirely via Windows Core APIs without requiring DOM access, browser extensions, or window context switching.

## 🚀 System Architecture

1. **Clipboard Hooking**: Monitors the Windows Clipboard buffer silently.
2. **Global Keyboard Hook (`pynput`)**: Listens for the `F9` key press securely at the OS level.
3. **Local LLM Engine (`llama.cpp`)**: Performs on-device inference via Vulkan GPU acceleration.
4. **Regex Extraction**: Dynamically parses Markdown code blocks to ensure 100% clean compilation payloads.
5. **Auto-Inject**: Refills the clipboard buffer with the raw code, ready to be pasted via `Ctrl+V`.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```powershell
   git clone https://github.com/yourusername/Clipboard-LLM-Daemon.git
   cd Clipboard-LLM-Daemon
   ```

2. **Initialize Python Environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Download LLM Models:**
   Execute the included PowerShell script to fetch the required binaries and GGUF models:
   ```powershell
   .\download_models.ps1
   ```

---

## ⚙️ Model Selection (1.5B vs 7B)

The daemon ships with two configurations to balance hardware limitations and mathematical reasoning capabilities:

### **Model: Qwen2.5-Coder-1.5B (Recommended for Speed)**
- **VRAM Footprint**: ~1.1 GB
- **Inference Latency**: ~4 seconds (RTX 4050)
- **Use Case**: Best for standard logic problems. The system applies a custom **Chain-of-Thought (CoT)** prompt to force the 1.5B model to calculate base cases accurately before generating code.

### **Model: Qwen2.5-Coder-7B (Recommended for Complex Logic)**
- **VRAM Footprint**: ~4.6 GB
- **Inference Latency**: ~20 seconds (RTX 4050)
- **Use Case**: Best for highly abstract mathematical puzzles where the smaller model's reasoning collapses.

**To switch models:**
Simply edit the `Start_Debug_Mode.bat` (or `Start_AutoWebCoder_Background.vbs`) and modify the launch target to either `start_llama_1.5B.bat` or `start_llama_7B.bat`. Update `llm_client.py` payload accordingly.

---

## 💻 Usage Instructions

### 1. Launch the Daemon
Double click **`Start_Debug_Mode.bat`**. 
Two silent processes will launch:
1. The LLaMA Inference Server (Vulkan backend).
2. The Python Daemon (Event Listener).

### 2. The Stealth Workflow
1. Highlight the problem description text on your screen.
2. Press **`Ctrl + C`** to copy the payload into the OS Clipboard.
3. Press **`F9`** to trigger the LLM Daemon. 
4. *Do not switch tabs.* Wait approximately 5-10 seconds in silence.
5. Press **`Ctrl + V`** to paste the generated, compile-ready code.

---

## 📜 Logging & Diagnostics

This system runs completely silent. There is NO console output (stdout). All runtime events, hook triggers, and inference latencies are securely logged to `autowebcoder.log` for post-execution auditing.

## 📄 License
MIT License. See `LICENSE` for more details.
