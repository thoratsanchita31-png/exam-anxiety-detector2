import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = []

# Load dataset
with open("dataset/train.txt", "r", encoding="utf-8") as file:
    for line in file:
        text, emotion = line.strip().split(";")
        data.append([text, emotion])

# Convert to DataFrame
df = pd.DataFrame(data, columns=["text", "emotion"])

# Show first 5 rows
print("First 5 rows:")
print(df.head())

# Dataset info
print("\nDataset Info:")
print(df.info())

# Emotion distribution
print("\nEmotion Distribution:")
print(df["emotion"].value_counts())

# Plot graph
plt.figure()
sns.countplot(x="emotion", data=df)
plt.title("Emotion Distribution")
plt.show()