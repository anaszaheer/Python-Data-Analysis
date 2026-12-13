from scipy import stats

group_a = [70, 75, 80, 85, 90]
group_b = [60, 65, 70, 75, 80]

result = stats.ttest_ind(group_a, group_b)

print("Test statistic:", result.statistic)
print("P-value:", result.pvalue)