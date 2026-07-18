from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class Question(BaseModel):
    question: str

@router.post("/ai-chat")
def ai_chat(q: Question):

    text = q.question.lower()

    if "safe url" in text or "url" in text:
        ans = "A safe URL uses HTTPS, belongs to a trusted domain, and does not contain suspicious keywords."

    elif "malware" in text:
        ans = "Malware is malicious software that can damage or steal information from your computer."

    elif "phishing" in text:
        ans = "Phishing is a cyber attack that tricks users into revealing passwords or personal information."

    elif "password" in text:
        ans = "Use at least 12 characters with uppercase, lowercase, numbers, and symbols."

    elif "email" in text:
        ans = "Avoid opening attachments or clicking links from unknown email senders."

    elif "virus" in text:
        ans = "Keep your antivirus updated and scan downloaded files regularly."

    else:
        ans = "Sorry, I don't have an answer for that. Please ask a cybersecurity-related question."

    return {"answer": ans}