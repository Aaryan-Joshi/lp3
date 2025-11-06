# In [1]:
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
from sklearn import preprocessing

# In [2]:
df = pd.read_csv()

# In [3]:
df.info()

# In [4]:
df.head()

# In [5]:
df.corr().style.background_gradient(cmap='BuGn')

# In [6]:
df.drop(['BloodPressure', 'SkinThickness'], axis=1, inplace=True)

# In [7]:
df.isna().sum()

# In [8]:
df.describe()

# In [9]:
hist = df.hist(figsize=(20,16))

# In [10]:
X=df.iloc[:, :df.shape[1]-1]       #Independent Variables
y=df.iloc[:, -1]                   #Dependent Variable
X.shape, y.shape

# In [11]:
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_sta
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# In [12]:
def knn(X_train, X_test, y_train, y_test, neighbors, power):
    model = KNeighborsClassifier(n_neighbors=neighbors, p=power)
    # Fit and predict on model
    # Model is trained using the train set and predictions are made based on the te
    y_pred=model.fit(X_train, y_train).predict(X_test)
    print(f"Accuracy for K-Nearest Neighbors model \t: {accuracy_score(y_test, y_pr
    cm = confusion_matrix(y_test, y_pred)
    print(f'''Confusion matrix :\n

    | Positive Prediction\t| Negative Prediction
    ---------------+------------------------+----------------------
    Positive Class | True Positive (TP) {cm[0, 0]}\t| False Negative (FN) {cm[0, 1
    ---------------+------------------------+----------------------
    cr = classification_report(y_test, y_pred)
    print('Classification report : \n', cr)

# In [13]:
param_grid = {
    'n_neighbors': range(1, 51),
    'p': range(1, 4)
}
grid = GridSearchCV(estimator=KNeighborsClassifier(), param_grid=param_grid, cv=5)
grid.fit(X_train, y_train)
grid.best_estimator_, grid.best_params_, grid.best_score_

# In [14]:
knn(X_train, X_test, y_train, y_test, grid.best_params_['n_neighbors'], grid.best_p
