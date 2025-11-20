import pandas as pd
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

df = pd.read_csv('df_customers.csv')
df = df[['customer_id', 'last_order_days', 'orders_count']]

scaler = StandardScaler()
scaled = scaler.fit_transform(df[['last_order_days', 'orders_count']])

kmeans = KMeans(n_clusters=5)
kmeans.fit(scaled)

df['cluster'] = kmeans.labels_

#Графік
plt.scatter(df['last_order_days'], df['orders_count'], c=df['cluster'])
plt.xlabel('last_order_days')
plt.ylabel('orders_count')
plt.savefig('clusters.png', dpi=200)
plt.show()

# Збереження
df.to_csv('clustered_customers.csv', index=False)
df.head()