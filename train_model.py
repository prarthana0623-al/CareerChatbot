import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import joblib

# 1. load your Excel
df1 = pd.read_csv("career_data.csv") 
df2 = pd.read_csv("ai_career_data.csv") 
df = pd.concat([df1, df2], ignore_index=True)
 # change to your real file name
X = df["Interests"]                      # column name of text
y = df["Career"]                         # column name of label

# 2. train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. build pipeline
model = make_pipeline(
    TfidfVectorizer(),
    LogisticRegression(max_iter=1000, class_weight="balanced")
)

# 4. train
model.fit(X_train, y_train)
print("Test accuracy:", model.score(X_test, y_test))

# 5. save model
joblib.dump(model, "career_model.pkl")
print("Saved new model as career_model.pkl")
