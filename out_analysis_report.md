# Data analysis report

## Key insights
- Dataset contains 1883 substances.
- 1064 substances (57%) have association sites (e.g. hydrogen bonding).
- Heaviest: icosamethylnonasiloxane (680.2 g/mol); lightest: methane (16.0 g/mol).
- Molar weight correlates with chain length m (r=0.69) and segment size sigma (r=0.29).

## Numeric summary

                count      mean      std      min       25%       50%       75%       max    skew
molarweight    1883.0  146.6916  77.6203  16.0430  100.0520  129.2460  173.9955  680.2210  2.0068
m              1883.0    4.0473   2.0717   0.9285    2.8203    3.5493    4.7007   23.3229  2.5929
sigma          1883.0    3.6826   0.4021   1.9000    3.4643    3.6968    3.9210    5.0700 -0.4644
epsilon_k      1883.0  266.3171  57.4284  50.0000  237.0499  260.5644  293.2643  550.0000  0.6259
log_epsilon_k  1883.0    2.4149   0.0983   1.6990    2.3748    2.4159    2.4673    2.7404 -0.9511

## Strongest correlations

  feature_a     feature_b  correlation  abs_correlation
  epsilon_k log_epsilon_k     0.970958         0.970958
molarweight             m     0.686462         0.686462
      sigma log_epsilon_k     0.529808         0.529808
      sigma     epsilon_k     0.527884         0.527884
molarweight         sigma     0.285517         0.285517
