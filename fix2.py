import pandas as pd

deliveries = pd.read_csv('deliveries.csv')
print("Deliveries columns:")
print(list(deliveries.columns))