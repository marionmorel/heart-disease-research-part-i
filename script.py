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

# Task 6
num_patients = len(heart)
print(num_patients)

# Task 7
num_highfbs_patients = np.sum(heart.fbs)
print(num_highfbs_patients)

# Task 8
print(0.08*num_patients)

# Task 9
from scipy.stats import binomtest

# Task 10
pval = binomtest(int(num_highfbs_patients), num_patients, 0.08, alternative='greater').pvalue
print(pval)