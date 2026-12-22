import os, socket, time
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def test(label):
    for model in ["gemini-3.5-flash-lite", "gemini-3.8-flash"]:
        start = time.perf_counter()
        try:
            client.models.generate_content(model=model, contents="Say hi")
            result = "ok"
        except Exception as e:
            result = f"failed: {e}"
        print(label, model, f"{time.perf_counter() - start:.1f}s", result, flush=True)

test("normal")

# Repeat using IPv4 only
original = socket.getaddrinfo
socket.getaddrinfo = lambda host, port, family=0, *a, **k: original(host, port, socket.AF_INET, *a, **k)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
test("ipv4")