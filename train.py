import os
from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

DATA = [
    # Spam / Phishing (1)
    ("URGENT: Your bank account has been suspended. Verify immediately at http://bit.ly/3xFake", 1),
    ("Congratulations! You won $5000 free money. Click here to claim now.", 1),
    ("Your password expired today. Confirm immediately to avoid losing access.", 1),
    ("Limited time offer! Get 90% off luxury watches, act now!", 1),
    ("Security Alert: Unusual sign-in detected. Login at http://192.168.1.5/verify", 1),
    ("Claim your free gift card before midnight! Click here now.", 1),
    ("Final notice: Pay your overdue invoice immediately or account will be locked.", 1),
    ("You have been selected as a lucky winner! Send your bank details to claim.", 1),
    ("Verify your PayPal account now to prevent permanent suspension.", 1),
    ("Exclusive crypto investment: double your money in 24 hours, guaranteed!", 1),
    ("Your Netflix payment failed. Update billing info at http://tinyurl.com/fake-pay", 1),
    ("Action required: Confirm your identity immediately to unlock your mailbox.", 1),
    ("Free iPhone 16 giveaway! Click the link and enter your card details.", 1),
    ("Tax refund approved! Submit your bank account number here immediately.", 1),
    ("Hot deal: Buy cheap meds online with no prescription needed.", 1),
    ("Your parcel is held at customs. Pay $2 fee via http://bit.ly/fake-ship", 1),
    # Safe / Ham (0)
    ("Hi team, tomorrow's placement training session starts at 1:00 PM.", 0),
    ("Can you share the notes from today's pointers lecture?", 0),
    ("Let's meet at the library at 4 PM to review our project slides.", 0),
    ("Your GitHub pull request #4 was merged into main.", 0),
    ("Reminder: Submit your lab assignment on the portal by Friday.", 0),
    ("Thanks for sending over the resume draft, I left a few comments.", 0),
    ("Are we still on for the gym session at 6:30 PM?", 0),
    ("Attached is the updated schedule for next week's assessments.", 0),
    ("Hey, did you manage to fix that FastAPI import error?", 0),
    ("The faculty adviser approved our project abstract for this semester.", 0),
    ("Please find the meeting agenda for Monday morning attached.", 0),
    ("Good luck on your C programming test today!", 0),
    ("I pushed the latest changes to the develop branch, please take a look.", 0),
    ("Dinner is ready whenever you finish your study block.", 0),
    ("Here is the documentation link for scikit-learn pipelines.", 0),
    ("Let me know once you've deployed the app so I can test the endpoint.", 0),
]

texts, labels = zip(*DATA)
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.25, random_state=42, stratify=labels
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), stop_words="english")),
    ("clf", MultinomialNB()),
])

model.fit(X_train, y_train)
preds = model.predict(X_test)

print(classification_report(y_test, preds, target_names=["Safe", "Spam"]))

model_path = os.path.join(os.path.dirname(
    os.path.abspath(__file__)), "model.joblib")
joblib.dump(model, model_path)
print(f"Saved trained model to {model_path}")
