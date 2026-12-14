from scipy import stats

# Independent t-test
group_a = [70, 75, 80, 85, 90]
group_b = [60, 65, 70, 75, 80]

result = stats.ttest_ind(group_a, group_b)

print("Independent t-test: ", result)
print("Test Statistics: ", result.statistic)
print("P-Value: ", result.pvalue)


# Dependent t-test (before and after traning)
before = [50, 60, 55, 70, 65]
after = [60, 65, 65, 75, 75]

result = stats.ttest_rel(before, after)

print("Dependent t-test: ", result)
print("Test Statistic: ", result.statistic)
print("P-Value: ", result.pvalue)


#ANOVA
class_a = [70, 75, 80]
class_b = [60, 65, 70]
class_c = [85, 90, 95]

result = stats.f_oneway(class_a, class_b, class_c)

print("ANOVA: ", result)
print("Statistic: ", result.statistic)
print("P-Value: ", result.pvalue)