from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Union
import math
import requests
import os

app = FastAPI()

OFFICIAL_EMAIL = "jhanak0618.be23@chitkara.edu.in"  

# ---------------- HEALTH API ----------------
@app.get("/health")
def health():
    return {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL
    }

# ---------------- BFHL API ----------------
class InputData(BaseModel):
    fibonacci: int | None = None
    prime: List[int] | None = None
    lcm: List[int] | None = None
    hcf: List[int] | None = None
    AI: str | None = None

@app.post("/bfhl")
def bfhl(data: InputData):
    try:
        if data.fibonacci is not None:
            n = data.fibonacci
            if n < 0:
                raise HTTPException(status_code=400, detail="Invalid number")
            fib = [0, 1]
            for i in range(2, n):
                fib.append(fib[-1] + fib[-2])
            return success_response(fib[:n])

        if data.prime is not None:
            primes = []
            for num in data.prime:
                if num > 1 and all(num % i != 0 for i in range(2, int(math.sqrt(num)) + 1)):
                    primes.append(num)
            return success_response(primes)

        if data.lcm is not None:
            lcm_val = data.lcm[0]
            for num in data.lcm[1:]:
                lcm_val = abs(lcm_val * num) // math.gcd(lcm_val, num)
            return success_response(lcm_val)

        if data.hcf is not None:
            hcf_val = data.hcf[0]
            for num in data.hcf[1:]:
                hcf_val = math.gcd(hcf_val, num)
            return success_response(hcf_val)

        if data.AI is not None:
            answer = call_gemini(data.AI)
            return success_response(answer)

        raise HTTPException(status_code=400, detail="Invalid input")

    except Exception:
        raise HTTPException(status_code=500, detail="Server error")


def success_response(result):
    return {
        "is_success": True,
        "official_email": OFFICIAL_EMAIL,
        "data": result
    }
def call_gemini(question):
    API_KEY = "AIzaSyA46l3o0PEvC8P3SU7lIxOSxNNpjwwI2P8"

    url = f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={API_KEY}"

    headers = {
        "Content-Type": "application/json"
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": question}
                ]
            }
        ]
    }

    response = requests.post(url, headers=headers, json=payload)

    print(response.text)  # IMPORTANT: shows Gemini response

    data = response.json()

    return data["candidates"][0]["content"]["parts"][0]["text"]