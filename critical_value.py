from scipy import stats

critical_value = stats.norm.ppf(0.975)

print(critical_value)

# stats.norm refers to the standard normal distribution.
# ppf() finds the value corresponding to a given cumulative probability.
# 0.975 represents 97.5% of the distribution.

# Why 0.975?
# Because we're using a two-tailed test with a significance level of 0.05.
# We divide 0.05 into two tails:
# - Left tail: 0.025
# - Right tail: 0.025
# Therefore, the cumulative probability for the upper critical value is:
# 1 - 0.025 = 0.975

# - CDF (Cumulative Distribution Function) = You have a value. Find its probability.
# - PPF (Percent Point Function) = You have a probability. Find its value.