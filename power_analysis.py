from statsmodels.stats.power import TTestIndPower

analysis = TTestIndPower()

sample_size = analysis.solve_power(
    effect_size=0.5,
    power=0.8,
    alpha=0.05
)

print(sample_size)