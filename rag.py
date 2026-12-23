import os
from google import genai
from pypdf import PdfReader

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

reader = PdfReader("book.pdf")
pieces = []
for page in reader.pages:
    text = page.extract_text() or ""
    for i in range(0, len(text), 800):
        pieces.append(text[i:i+800])

def find_best(question):
    words = set(question.lower().split())
    scored = []
    for piece in pieces:
        score = len(words & set(piece.lower().split()))
        scored.append((score, piece))
    scored.sort(reverse=True)
    return [p for s, p in scored[:3]]

print("Book bot ready. Type quit to stop.")

while True:
    question = input("You: ")
    if question.lower() == "quit":
        break
    context = "\n\n".join(find_best(question))
    prompt = "Answer using only this text:\n" + context + "\n\nQuestion: " + question
    reply = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    print("Bot:", reply.text)