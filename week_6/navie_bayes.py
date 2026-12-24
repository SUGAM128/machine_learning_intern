import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

data = {
    "message": [
        "Congratulations you won a free prize",
        "Claim your free cash reward now",
        "Win a free mobile phone today",
        "You have won a lottery prize",
        "Click here to claim your reward",
        "Free entry in a prize competition",
        "Get free money now",
        "Urgent claim your cash prize",
        "Hey how are you",
        "Are you coming to class today",
        "Let's meet tomorrow",
        "Please call me when you are free",
        "I will see you soon",
        "Did you finish your homework",
        "Are we going out today",
        "Thank you for your help",
        "Please send me the assignment",
        "See you at school tomorrow",
        "Call me when you reach home",
        "Have a nice day"
    ],
    "label": [
        "spam", "spam", "spam", "spam", "spam",
        "spam", "spam", "spam",
        "ham", "ham", "ham", "ham", "ham",
        "ham", "ham", "ham", "ham", "ham", "ham", "ham"
    ]
}

df = pd.DataFrame(data)

X = df["message"]
y = df["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

vectorizer = TfidfVectorizer()

X_train = vectorizer.fit_transform(X_train)
X_test = vectorizer.transform(X_test)

model = MultinomialNB()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred, labels=["ham", "spam"]))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

new_messages = [
    "Congratulations you won free money",
    "Hey are you coming home"
]

new_messages_vectorized = vectorizer.transform(new_messages)

predictions = model.predict(new_messages_vectorized)

print("\nNew Message Predictions:")

for i in range(len(new_messages)):
    print(new_messages[i], "->", predictions[i])