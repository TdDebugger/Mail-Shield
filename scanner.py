RED_FLAGS = [
    "urgent", "verify your account", "click here", "act now",
    "suspended", "winner", "free money", "password expired",
    "confirm immediately", "limited time", "bank details"
]

def scan_email(text: str) -> None:
    lower_text = text.lower()
    hits = [phrase for phrase in RED_FLAGS if phrase in lower_text]
    score = min(len(hits) * 25, 100)

    print(f"\nRisk Score: {score}/100")
    if hits:
        print("Flagged phrases:", ", ".join(hits))
    else:
        print("No obvious phishing keywords detected.")

if __name__ == "__main__":
    email_text = input("Paste email text to scan: ")
    scan_email(email_text)
