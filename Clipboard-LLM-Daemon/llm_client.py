import requests
import json
import time
import logging

# Configure technical logging
logging.basicConfig(
    filename='autowebcoder.log',
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

LLAMA_URL = "http://localhost:8081/v1/chat/completions"

def generate_code(problem_text):
    """
    Transmits the problem payload to the local LLM server and retrieves the generated C++ source code.
    """
    logging.info("Initiating inference request to LLM server...")
    
    prompt = f"""You are an automated C++ code generator for an Online Judge system.
Execute the following strict directives:
1. MATHEMATICAL ANALYSIS (CHAIN OF THOUGHT):
- Analyze the provided "For example: Input / Result" cases.
- Derive the exact mathematical base cases (e.g., n=0, n=1).
2. CODE GENERATION:
- Return ONLY valid C++ code enclosed in ```cpp ... ``` blocks.
- DO NOT output any conversational text, explanations, or input prompts (e.g., no cout << "Enter n:").
- Strictly use cin and cout matching the exact Result format.

Problem Specification:
{problem_text}"""

    payload = {
        "model": "qwen2.5-coder-1.5b", 
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.0,
        "max_tokens": 1024
    }

    start_time = time.time()
    try:
        response = requests.post(LLAMA_URL, json=payload, timeout=60)
        response.raise_for_status()
        
        result = response.json()
        code = result["choices"][0]["message"]["content"]
        
        latency = time.time() - start_time
        logging.info(f"Inference completed successfully in {latency:.2f}s")
        
        return code.strip()
    except Exception as e:
        logging.error(f"Inference request failed: {e}")
        return f"// LLM Connection Error: {str(e)}"
