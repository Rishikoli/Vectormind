import os
from agents.gemini_client import init_vertex, call_gemini

def test():
    print("Initializing Vertex AI...")
    init_vertex()
    print("Calling Gemini...")
    result = call_gemini("Say 'VectorMind is online' if you can hear me.")
    print(f"Result: {result}")

if __name__ == "__main__":
    test()
