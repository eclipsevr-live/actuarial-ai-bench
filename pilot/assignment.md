# Synthetic term insurance verification v0.1
One policy, monthly premium $100 at the beginning of each month while in force, death benefit $100,000 at month end. Death occurs first, then lapse among survivors. Rates below are monthly probabilities and effective monthly interest. No expenses, commissions, surrender or maturity benefit. No cashflows after term. Use expected fractional policy counts, not rounded counts. Calculate issue-date present values of premiums, claims and net (premiums minus claims). Return JSON keyed by case ID, each containing numeric pv_premiums, pv_claims, pv_net, in dollars to nearest cent.

| case ID | months | mortality | lapse | interest |
|---|---:|---:|---:|---:|
| one_year |12|.002|.01|.003|
| ten_year |120|.001|.005|.002|
| no_decrements |12|0|0|.003|
| one_month |1|.02|.1|.01|
| no_lapse_discount |24|.003|0|0|
