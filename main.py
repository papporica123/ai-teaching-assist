from groq import generate_response
import re
import streamlit as st
def looks_incomplete(text:str) -> bool:
    if not text or len(text.strip()) < 10:
        return True
    t=text.strip()
    if t.endswith(("**", "*", "-", "_", ":", ",", "(", "[", "{")):
        return True
    if re.search(r"\d+\.\s*\*\*$", t):
        return True
    if not re.search(r"[.!?]\s*$", t):
        return True
    return False
def complete_answer(question: str, max_rounds: int=2) -> str:
    base_prompt=(
        "Answer clearly in numbered points."
        "do not cut sentences. Finish each point fully.\n\n"
        f"Question:{question}"
    )
    ans=generate_response(base_prompt, temperature=0.3, max_tokens=1024)
    rounds=0
    while rounds < max_rounds and looks_incomplete(ans):
        cont_prompt=(
            "Continue Exactly from where you stopped."
            "do not repeat earlier text."
            "finish the incomplete point and complete the answer.\n\n"
            
        )