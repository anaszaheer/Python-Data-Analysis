from scipy import stats

group_a = [2, 3, 3, 4, 5]
group_b = [1, 2, 2, 3, 4]

result = stats.mannwhitneyu(group_a, group_b)

print("Mann-Whitney U Test: ", result)
print("U Statistics: ", result.statistic)
print("P-value: ", result.pvalue)