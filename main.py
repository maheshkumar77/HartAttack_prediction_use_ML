import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
df=pd.read_csv('/content/data.csv')
df.head()
df.info()
print(df.columns.tolist())
df.replace('?',np.nan,inplace=True)
cols = [
    'age','sex','cp','trestbps','chol','fbs','restecg',
    'thalach','exang','oldpeak','slope','ca','thal','num       '
]
df[cols]=df[cols].apply(pd.to_numeric,errors='coerce')
df.fillna(df.median(), inplace=True)
df['target']=(df['num       ']>0).astype(int)
x = df[['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']].replace('?', np.nan)


y=df['target']
X_train, X_test, y_train, y_test = train_test_split(
    x, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
model = LogisticRegression(max_iter=1000,class_weight='balanced')

model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Create feature importance
importance = pd.Series(
    model.coef_[0],
    index=x.columns
).sort_values()

# Plot
plt.figure()
importance.plot(kind='barh')
plt.xlabel("Coefficient value")
plt.ylabel("Features")
plt.title("Dominant Features in Heart Disease Prediction")
plt.show()
cm = confusion_matrix(y_test, y_pred)
print(cm)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["No Heart Disease", "Heart Disease"]
)

disp.plot()
plt.title("Confusion Matrix - Heart Attack Prediction")
plt.show()

