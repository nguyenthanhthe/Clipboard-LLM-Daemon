import time
import sys
import threading
import pyperclip
import re
import logging
from pynput import keyboard
from llm_client import generate_code

# Configure technical logging
logging.basicConfig(
    filename='autowebcoder.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def process_f9_task():
    logging.info("Trigger event captured: F9 Key Pressed. Initiating processing pipeline.")
    
    # Extract clipboard buffer
    problem_text = pyperclip.paste().strip()
    if not problem_text:
        logging.warning("Clipboard buffer is empty. Aborting operation.")
        return
        
    logging.info(f"Payload extracted from clipboard. Buffer length: {len(problem_text)} bytes.")
    logging.info("Transmitting payload to local LLM server...")
    
    try:
        cpp_code = generate_code(problem_text)
        
        # Regex extraction to filter out non-code tokens
        match = re.search(r"```(?:cpp|c\+\+|c)\n(.*?)\n```", cpp_code, re.IGNORECASE | re.DOTALL)
        if match:
            clean_code = match.group(1).strip()
            logging.info("Regex extraction successful: Valid C++ code block parsed.")
        else:
            clean_code = cpp_code.replace("```cpp\n", "").replace("```c++\n", "").replace("```\n", "").replace("```", "").strip()
            logging.info("Regex extraction failed. Applied fallback substring replacement.")
        
        logging.info("Injecting output payload into clipboard buffer...")
        pyperclip.copy(clean_code)
        
        logging.info("Pipeline execution completed successfully. Clipboard updated.")
    except Exception as e:
        logging.error(f"Critical failure during pipeline execution: {str(e)}")

def on_f9_press():
    # Dispatch processing to a daemon thread to prevent blocking the pynput global hook
    threading.Thread(target=process_f9_task, daemon=True).start()

def main():
    logging.info("AutoWebCoder Daemon Service initialized. Waiting for trigger events...")
    
    with keyboard.GlobalHotKeys({'<f9>': on_f9_press}) as h:
        h.join()

if __name__ == '__main__':
    main()
