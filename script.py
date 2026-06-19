# import libraries
import pandas as pd
import numpy as np

# load data
heart = pd.read_csv('heart_disease.csv')
yes_hd = heart[heart.heart_disease == 'presence']
no_hd = heart[heart.heart_disease == 'absence']

# Task 1
chol_hd = yes_hd.chol

# Task 2
print(np.mean(chol_hd))

# Task 3
from scipy.stats import ttest_1samp
tstat, pval = ttest_1samp(chol_hd, 240)

# Task 4
print(pval/2)

# Task 5
chol_no_hd = no_hd.chol
print(np.mean(chol_no_hd))
tstat, pval = ttest_1samp(chol_no_hd, 240)
print(pval/2)