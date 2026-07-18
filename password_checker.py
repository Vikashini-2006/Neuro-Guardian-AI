from fastapi import APIRouter
from pydantic import BaseModel
import re

router = APIRouter()

class PasswordRequest(BaseModel):
    password: str

@router.post("/check-password")
def check_password(data: PasswordRequest):

    password = data.password
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Minimum 8 characters required")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add one lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add one number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add one special character")

    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "suggestions": suggestions
    }