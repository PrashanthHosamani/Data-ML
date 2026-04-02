import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#read the data set

df = pd.read_csv('Real_Estate_Sales_2001-2022_GL.csv')

print("\n The No of rows and columns I have loaded: ")
print(df.shape)

print("\nFirst few rows of the dataset")
print(df.head())

print("\Basic info of dataset")
print(df.info())

print("\n Basic stats of the dataset")
print(df.describe())

print("\nMissing values in each column:")
print(df.isnull().sum())

df = pd.read_csv('Real_Estate_Sales_2001-2022_GL.csv', low_memory=False)

df['Date Recorded'] = pd.to_datetime(df['Date Recorded'])

# 3. Create new time‐based features
df['Year']  = df['Date Recorded'].dt.year
df['Month'] = df['Date Recorded'].dt.month

# 4. Remove any rows where Sale Amount is 0
df = df[df['Sale Amount'] > 0]

# 5. Create a price‐to‐assessment ratio feature
df['Price_to_Assessment_Ratio'] = df['Sale Amount'] / df['Assessed Value']
#value>1 means sale price axceeded assessment and <1 means below assessment

# 6. Display info & basic stats on cleaned DataFrame
print("\nCleaned Dataset Information:")
print(df.info())

print("\nBasic Statistics of Key Numerical Columns:")
print(df[['Assessed Value', 'Sale Amount', 'Sales Ratio', 'Price_to_Assessment_Ratio']].describe())

# 7. Save the cleaned dataset for later use
df.to_csv('cleaned_real_estate_data.csv', index=False)

df.replace([np.inf, -np.inf], np.nan, inplace=True)

#re extreme outliers 

df = df[df['Sale Amount'] <= 100_000_000]

df = df[df['Assessed Value'] > 0]

df['Price_to_Assessment_Ratio'] = df['Sale Amount'] / df['Assessed Value']

print(df[['Sale Amount', 'Assessed Value', 'Price_to_Assessment_Ratio']].describe())

# 1. Global style settings
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size']     = 12

def plot_time_trends():
    # a) Start a new figure
    plt.figure()

    # b) Aggregate by Year
    yearly_data = df.groupby('Year').agg({
        'Sale Amount':    'mean',
        'Assessed Value': 'mean'
    })

    # c) Plot each series
    plt.plot(yearly_data.index,
             yearly_data['Sale Amount'],
             marker='o',
             label='Sale Amount',
             linewidth=2)

    plt.plot(yearly_data.index,
             yearly_data['Assessed Value'],
             marker='s',
             label='Assessed Value',
             linewidth=2)

    # d) Decorations
    plt.title('Average Property Values (2001–2022)')
    plt.xlabel('Year')
    plt.ylabel('Amount ($)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    # e) Render
    plt.show()






