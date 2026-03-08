import pandas as pd
import re

data = []

# Load dataset
with open("dataset/train.txt", "r", encoding="utf-8") as file:
    for line in file:
        text, emotion = line.strip().split(";")
        data.append([text, emotion])

# Create DataFrame
df = pd.DataFrame(data, columns=["text", "emotion"])

# Emotion to Anxiety Mapping
emotion_to_anxiety = {
    "joy": "Low Anxiety",
    "love": "Low Anxiety",
    "sadness": "Moderate Anxiety",
    "surprise": "Moderate Anxiety",
    "fear": "High Anxiety",
    "anger": "High Anxiety"
}

# Create new column
df["anxiety_level"] = df["emotion"].map(emotion_to_anxiety)

# Text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text

df["clean_text"] = df["text"].apply(clean_text)

# Keep required columns
processed_df = df[["clean_text", "anxiety_level"]]

# Save processed dataset
processed_df.to_csv("dataset/processed_anxiety_dataset.csv", index=False)

print("Dataset preprocessing completed!")
print(processed_df.head())