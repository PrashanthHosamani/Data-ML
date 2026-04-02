import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import scipy.stats as stats
from scipy.stats import (
    ttest_1samp, ttest_ind, shapiro,
    chi2_contingency, norm, uniform, biom, poisson
)
from statsmodels.stats.wightstats import ztest
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.tools.tools import add_constant

#Generate sample data
np.random.seed(42)
data = np.random.normal(loc=50, scale=10, size=100)
data

#---------------------------------------------

#1. Descriptive statistics

#-----------------------------------------------

print("\n--- Descriptive Statistics ----")
df = pd.DataFrame(data, columns=["Scores"])
print(df.described())
print("Skewness:", df['Scores'].skew())#Measures asymmetry (0 = symmetric)
#Zero Skew (Skew = 0): Perfectly symmetric (like a normal distribution)

#positive Skew (Skew > 0); Right-tailed - most values are on the left, with a few
#Pulling the tail to the right

#Negative Skew (Skew < 0); Left-tailed - most vlaues are in the right, with few
#pulling the tail to the left
sns.title("negetively Skwed Distribution")
plt.show()

print("Kurtosis: ", df['Scores'].kurt()) #how heavy tails are (extremes)
#Normal Kurtosis (kurt = 3): similar to normal distribution - moderate tails

#high kurtosis (Kurt > 3): Heavy  tails - more outliers

#low kurtosis (Kurt < 3): Light tails - fewer outliers

sns.histoplot(df, kde=True)
plt.title("low Kurtosis (light tails)")
plt.show