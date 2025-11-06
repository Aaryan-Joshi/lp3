# Importing libraries
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn import metrics
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("C:\\Users\\vaishnavi\\OneDrive\\Desktop\\uber.csv")

# Basic info
df.info()
df.head()
df.describe()

# Drop unnecessary columns
df = df.drop(['Unnamed: 0', 'key'], axis=1)

# Handle missing values
df.dropna(axis=0, inplace=True)

# Remove incorrect coordinates
incorrect_coordinates = df.loc[
    (df.pickup_latitude > 90) | (df.pickup_latitude < -90) |
    (df.dropoff_latitude > 90) | (df.dropoff_latitude < -90) |
    (df.pickup_longitude > 180) | (df.pickup_longitude < -180) |
    (df.dropoff_longitude > 180) | (df.dropoff_longitude < -180)
]
df.drop(incorrect_coordinates.index, inplace=True, errors='ignore')

# Haversine distance function
def distance_transform(longitude1, latitude1, longitude2, latitude2):
    long1, lati1, long2, lati2 = map(np.radians, [longitude1, latitude1, longitude2, latitude2])
    dist_long = long2 - long1
    dist_lati = lati2 - lati1
    a = np.sin(dist_lati/2)**2 + np.cos(lati1) * np.cos(lati2) * np.sin(dist_long/2)**2
    c = 2 * np.arcsin(np.sqrt(a)) * 6371  # Earth radius in km
    return c

# Apply distance formula
df['Distance'] = distance_transform(
    df['pickup_longitude'], df['pickup_latitude'],
    df['dropoff_longitude'], df['dropoff_latitude']
)

# Remove outliers
df.drop(df[df['Distance'] >= 60].index, inplace=True)
df.drop(df[df['fare_amount'] <= 0].index, inplace=True)
df.drop(df[(df['fare_amount'] > 100) & (df['Distance'] < 1)].index, inplace=True)
df.drop(df[(df['fare_amount'] < 100) & (df['Distance'] > 100)].index, inplace=True)

# Correlation matrix
corr = df.corr()
corr.style.background_gradient(cmap='BuGn')

# Feature and target
X = df['Distance'].values.reshape(-1, 1)
y = df['fare_amount'].values.reshape(-1, 1)

# Standardization
std = StandardScaler()
X_std = std.fit_transform(X)
y_std = std.fit_transform(y)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_std, y_std, test_size=0.2, random_state=10)

# Linear Regression model
l_reg = LinearRegression()
l_reg.fit(X_train, y_train)

print("Training set score: {:.2f}".format(l_reg.score(X_train, y_train)))
print("Test set score: {:.7f}".format(l_reg.score(X_test, y_test)))

# Predictions
y_pred = l_reg.predict(X_test)

# Evaluation metrics
print('Mean Absolute Error:', metrics.mean_absolute_error(y_test, y_pred))
print('Mean Absolute % Error:', metrics.mean_absolute_percentage_error(y_test, y_pred))
print('Mean Squared Error:', metrics.mean_squared_error(y_test, y_pred))
print('Root Mean Squared Error:', np.sqrt(metrics.mean_squared_error(y_test, y_pred)))
print('R Squared (R²):', metrics.r2_score(y_test, y_pred))

# Visualization (Linear Regression)
plt.subplot(2, 2, 1)
plt.scatter(X_train, y_train, color='red')
plt.plot(X_train, l_reg.predict(X_train), color='blue')
plt.title("Fare vs Distance (Training Set)")
plt.xlabel("Distance")
plt.ylabel("Fare Amount")

plt.subplot(2, 2, 2)
plt.scatter(X_test, y_test, color='red')
plt.plot(X_train, l_reg.predict(X_train), color='blue')
plt.title("Fare vs Distance (Test Set)")
plt.xlabel("Distance")
plt.ylabel("Fare Amount")

plt.tight_layout()
plt.show()

# Random Forest Regressor model
rf_reg = RandomForestRegressor(n_estimators=100, random_state=10)
rf_reg.fit(X_train, y_train)

y_pred_RF = rf_reg.predict(X_test)

# Evaluation metrics for Random Forest
print('Mean Absolute Error (RF):', metrics.mean_absolute_error(y_test, y_pred_RF))
print('Mean Absolute % Error (RF):', metrics.mean_absolute_percentage_error(y_test, y_pred_RF))
print('Mean Squared Error (RF):', metrics.mean_squared_error(y_test, y_pred_RF))
print('Root Mean Squared Error (RF):', np.sqrt(metrics.mean_squared_error(y_test, y_pred_RF)))
print('R Squared (R²) (RF):', metrics.r2_score(y_test, y_pred_RF))

# Comparison table
cols = ['Model', 'RMSE', 'R-Squared']
result_tabulation = pd.DataFrame(columns=cols)

linreg_metrics = pd.DataFrame([[
    "Linear Regression model",
    np.sqrt(metrics.mean_squared_error(y_test, y_pred)),
    metrics.r2_score(y_test, y_pred)
]], columns=cols)

rf_metrics = pd.DataFrame([[
    "Random Forest Regressor model",
    np.sqrt(metrics.mean_squared_error(y_test, y_pred_RF)),
    metrics.r2_score(y_test, y_pred_RF)
]], columns=cols)

result_tabulation = pd.concat([linreg_metrics, rf_metrics], ignore_index=True)
print(result_tabulation)

# Visualization for Random Forest
plt.scatter(X_test, y_test, c='b', alpha=0.5, marker='.', label='Real')
plt.scatter(X_test, y_pred_RF, c='r', alpha=0.5, marker='.', label='Predicted')
plt.xlabel('Distance')
plt.ylabel('Fare Amount')
plt.grid(color='#D3D3D3', linestyle='solid')
plt.legend(loc='lower right')
plt.show()
