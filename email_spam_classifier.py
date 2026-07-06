import pandas as pd
import matplotlib.pyplot as plt

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("dataset/spam.csv")

# Convert text into numbers
vectorizer = CountVectorizer()

X = vectorizer.fit_transform(df["Message"])
y = df["Label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = MultinomialNB()

model.fit(X_train, y_train)

# Predict
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", round(accuracy * 100, 2), "%")

# Test message
message = [
    "Congratulations! You won a free laptop."
]

message_vector = vectorizer.transform(message)

prediction = model.predict(message_vector)

print("Prediction:", prediction[0])

# Graph
plt.bar(
    ["Accuracy"],
    [accuracy * 100]
)

plt.title("Email Spam Classifier")

plt.ylabel("Accuracy (%)")

plt.show()