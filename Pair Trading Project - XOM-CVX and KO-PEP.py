#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import os

# Looks in the notebook folder first, then in Downloads
folder = '.' if os.path.exists('KO.csv') else os.path.expanduser('~/Downloads')

d = {}
for t in ['KO', 'PEP', 'XOM', 'CVX']:
    df = pd.read_csv(os.path.join(folder, t + '.csv')).dropna(subset=['Date'])
    df['Date'] = pd.to_datetime(df['Date'])
    d[t] = df.set_index('Date')['Adj. Close'].astype(float)

prices = pd.DataFrame(d).sort_index()
prices.to_csv('prices.csv')

print(prices.shape)
print(prices.tail())


# 

# In[2]:


import matplotlib.pyplot as plt

(prices[['KO','PEP']] / prices[['KO','PEP']].iloc[0]).plot(figsize=(10,4), title='KO vs PEP')
(prices[['XOM','CVX']] / prices[['XOM','CVX']].iloc[0]).plot(figsize=(10,4), title='XOM vs CVX')
plt.show()

print(prices.pct_change().corr().round(2))


# In[3]:


ratio = prices['KO'] / prices['PEP']

ratio.plot(figsize=(10, 4), title='KO / PEP ratio')
plt.axhline(ratio.mean(), color='red')
plt.show()


# In[4]:


ratio1 = prices['XOM'] / prices['CVX']
ratio1.plot(figsize=(10, 4), title='XOM / CVX ratio')
plt.axhline(ratio1.mean(), color='red')
plt.show()


# In[5]:


z = (ratio1 - ratio1.rolling(60).mean()) / ratio1.rolling(60).std()

ratio1.plot(figsize=(10, 4), title='XOM / CVX signals')
ratio1[z > 2].plot(style='ro')
ratio1[z < -2].plot(style='go')
plt.show()


# In[6]:


daily = prices['XOM'].pct_change() - prices['CVX'].pct_change()

position = 0
positions = []

for value in z:
    if value < -2:
        position = 1
    elif value > 2:
        position = -1
    elif position == 1 and value > 0:
        position = 0
    elif position == -1 and value < 0:
        position = 0
    positions.append(position)
    
    
profit = pd.Series(positions, index=z.index).shift(1) * daily

profit.cumsum().plot(figsize=(10, 4), title='Total profit over time')
plt.show()
print('Total profit:', round(profit.sum(), 3))


# In[7]:


pos = pd.Series(positions, index=z.index).shift(1)
trades = pos.diff().abs().fillna(0)


# In[8]:


print(trades)


# In[10]:


cost = trades * 0.001
profit_after = profit - cost


# In[12]:


print('Number of trades:', int(trades.sum()))
print('Profit before costs:', round(profit.sum(), 3))
print('Profit after costs:', round(profit_after.sum(), 3))


# XOM/CVX 
# Total trades are 45
# Profit before cost is 0.267
# Profit after cost is 0.222

# In[13]:


profit.cumsum().plot(label='Before costs')
profit_after.cumsum().plot(label='After costs')
plt.legend()
plt.show()


# In[14]:


print(profit_after.groupby(profit_after.index.year).sum().round(3))


# In[24]:


print('2021 to 2023:', round(profit_after.loc[:'2023'].sum(), 3))
print('2024 to 2026:', round(profit_after.loc['2024':].sum(), 3))


# XOM/CVX:
# 2021 to 2023 profit is 0.305
# 2024 to 2026 profit is -0.083

# In[16]:


ratio_ko = prices['KO'] / prices['PEP']
z2 = (ratio_ko - ratio_ko.rolling(60).mean()) / ratio_ko.rolling(60).std()


# In[17]:


daily2 = prices['KO'].pct_change() - prices['PEP'].pct_change()


# In[18]:


position = 0
positions2 = []

for value in z2:
    if value < -2:
        position = 1
    elif value > 2:
        position = -1
    elif position == 1 and value > 0:
        position = 0
    elif position == -1 and value < 0:
        position = 0
    positions2.append(position)


# In[19]:


pos2 = pd.Series(positions2, index=z2.index).shift(1)
profit2 = pos2 * daily2
trades2 = pos2.diff().abs().fillna(0)
profit_after2 = profit2 - trades2 * 0.001


# In[23]:


print('Number of trades:', int(trades2.sum()))
print('Profit after costs:', round(profit_after2.sum(), 3))


# In[27]:


print(profit2.sum())


# KO/PEP:
# Total trades are 32
# Profit before costs are -0.5757 
# Profit after costs are -0.608

# Conclusion:
# Pairs trading worked only temporarily for XOM/CVX and failed for KO/PEP. Stocks that look related can drift apart, so a high correlation is not enough.
# 

# In[ ]:




