import subprocess
import tempfile
import os
import re
from typing import Dict, Any
from agents.gemini_client import call_gemini

def verify_numerically(query: str, reasoning_steps: list) -> Dict[str, Any]:
    """
    Agent 5: Numerical Sandbox
    Generates Python code to verify formulas found in the reasoning steps.
    """
    steps_text = "\n".join([f"Step {s.get('step_number')}: {s.get('content')}" for s in reasoning_steps])
    
    prompt = f"""
    You are a Scientific Computation Agent.
    Query: {query}
    Reasoning Steps:
    {steps_text}
    
    Your goal is to write a Python script that numerically verifies the key formulas or constants mentioned in the reasoning.
    
    Requirements:
    1. Define all constants with units in comments.
    2. Use `numpy` if helpful.
    3. Print the results clearly with labels.
    4. Handle a specific example case (e.g., if checking binary stars, use Sirius A and B values).
    5. If the verification involves a trend (e.g., force vs distance), generate a JSON block at the end of the output (after prints) like:
       PLOT_DATA: [{"x": 1, "y": 10}, {"x": 2, "y": 5}, ...]
    
    Return ONLY the raw Python code. Do not include markdown formatting like ```python.
    """
    
    code = call_gemini(prompt)
    if not code:
        return {"status": "error", "message": "Failed to generate verification code."}

    # Clean up code (remove markdown if agent ignored instructions)
    code = re.sub(r'^```python\n', '', code)
    code = re.sub(r'\n```$', '', code)
    code = code.strip()

    try:
        with tempfile.NamedTemporaryFile(suffix=".py", delete=False) as tmp:
            tmp.write(code.encode('utf-8'))
            tmp_path = tmp.name
        
        # Execute the code
        result = subprocess.run(['python3', tmp_path], capture_output=True, text=True, timeout=5)
        os.unlink(tmp_path)
        
        # Extract Plot Data if present
        plot_data = []
        if "PLOT_DATA:" in result.stdout:
            try:
                parts = result.stdout.split("PLOT_DATA:")
                import json
                plot_data = json.loads(parts[1].strip())
            except:
                pass

        return {
            "status": "success" if result.returncode == 0 else "error",
            "code": code,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "plot_data": plot_data
        }
    except Exception as e:
        return {"status": "error", "message": str(e), "code": code}
