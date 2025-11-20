#генерація синтетичних даних(.csv)
import pandas as pd
import numpy as np

np.random.seed(42)

n_vip = 50 # кількість VIP клієнтів
n_med = 100 # кількість середніх клієнтів
n_low = 50 # кількість низьких клієнтів

# Генерація даних
vip_total_spent = np.abs(np.random.normal(
    loc=2000,
    scale=300,
    size=n_vip
)).astype(int)
#Кількість замовлень
vip_order_count = np.random.poisson(
    lam=15, # середня кількість замовлень
    size=n_vip
)
#Середній чек
vip_avg_order = (vip_total_spent / np.where(vip_order_count ==0, 1,vip_order_count)).astype(int)
# кількості днів від останнього замовлення
vip_last_order_days = np.random.randint(1,10, size=n_vip)


# Витрати середніх клієнтів
med_total_spent = np.abs(np.random.normal(loc=500, scale=100,size=n_med)).astype(int)
#Кількість замовлень
med_order_count = np.random.poisson(lam=10,size=n_med)
#Середній чек
med_avg_order = (med_total_spent / np.where(med_order_count ==0, 1,med_order_count)).astype(int)
# кількості днів від останнього замовлення
med_last_order_days = np.random.randint(10,40, size=n_med)

# Витрати низьких клієнтів
low_total_spent = np.abs(np.random.normal(loc=100, scale=50,size=n_low)).astype(int)
#Кількість замовлень
low_order_count = np.random.poisson(lam=2,size=n_low)
#Середній чек
low_avg_order = (low_total_spent /  np.where(low_order_count ==0, 1,low_order_count)).astype(int)
# кількості днів від останнього замовлення
low_last_order_days = np.random.randint(40,100, size=n_low)

##Генерація id від 1 кількості клієнтів
customer_id = np.arange(1, n_vip + n_med + n_low + 1)

total_spent = np.concatenate([vip_total_spent, med_total_spent, low_total_spent])
orders_count = np.concatenate([vip_order_count, med_order_count, low_order_count])
avg_order = np.concatenate([vip_avg_order, med_avg_order, low_avg_order])
last_order_days = np.concatenate([vip_last_order_days, med_last_order_days, low_last_order_days])

# Створення DataFrame
df_customers = pd.DataFrame({
    'customer_id': customer_id,
    'total_spent': total_spent,
    'orders_count': orders_count,
    'avg_order': avg_order,
    'last_order_days': last_order_days
})
# Збереження у CSV файл
df_customers.to_csv('df_customers.csv', index=False)
df_customers.head(10)

