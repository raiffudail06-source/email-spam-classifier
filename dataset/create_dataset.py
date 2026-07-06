import pandas as pd

data = {
    "Message": [
        "Congratulations! You won ₹100000. Claim now.",
        "Meeting at 5 PM today.",
        "Free recharge available. Click here.",
        "Can we have lunch tomorrow?",
        "You have won a free iPhone.",
        "Project submission is tomorrow.",
        "Limited time offer! Buy now.",
        "Please send the assignment.",
        "Win cash prizes instantly.",
        "Let's meet in the library."
    ],

    "Label": [
        "spam",
        "ham",
        "spam",
        "ham",
        "spam",
        "ham",
        "spam",
        "ham",
        "spam",
        "ham"
    ]
}

df = pd.DataFrame(data)

df.to_csv("dataset/spam.csv", index=False)

print("Dataset created successfully.")