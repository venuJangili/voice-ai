import os

# -------- BASE PATH --------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Create output folder if not exists
os.makedirs(OUTPUT_DIR, exist_ok=True)


# -------- CREATE FILE --------
def create_file(filename):
    path = os.path.join(OUTPUT_DIR, filename)

    with open(path, "w") as f:
        f.write("")

    return f"✅ File created at: {path}"


# -------- WRITE CODE --------
def write_code(filename, code):
    path = os.path.join(OUTPUT_DIR, filename)

    with open(path, "w") as f:
        f.write(code)

    return f"✅ Code written to: {path}"


# -------- SUMMARIZE TEXT --------
def summarize_text(text):
    summary = text[:150] + "..." if len(text) > 150 else text
    return f"📝 Summary:\n{summary}"


# -------- CHAT RESPONSE --------
def chat_response(text):
    return f"💬 AI says: {text}"