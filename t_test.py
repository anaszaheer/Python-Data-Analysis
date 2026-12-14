from scipy import stats

group_a = [70, 75, 80, 85, 90]
group_b = [60, 65, 70, 75, 80]

result = stats.ttest_ind(group_a, group_b)
stats.ttest_rel

print("Test Statistic: ", result.statistic)
print("P-Value: ", result.pvalue)

# Why ind?
# ind stands for independent.

# We use this test when the two groups contain different, unrelated participants.

# For example:
# - 20 students who attended lectures.
# - 20 different students who didn't.
# If the same 20 students took an exam before and after attending lectures, we'd consider a paired t-test instead.