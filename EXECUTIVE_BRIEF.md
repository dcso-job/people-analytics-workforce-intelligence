# Executive brief | Workforce intelligence pilot

**Fictional case study — not company evidence**

## Decision context
A hypothetical global people team wants to understand voluntary exit patterns and evaluate a predictive planning workflow. The synthetic baseline covers 5,000 people and 1,212 simulated exits in the subsequent 12 months (24.24%).

## Findings and action proposals
| Training-only synthetic signal | Possible action in a real pilot | Success measure |
|---|---|---|
| Customer Operations 34.2% and Sales & Partnerships 30.8% exit incidence, compared with training average 24.25% | Review staffing, scheduling and role expectations with teams; conduct voluntary listening sessions | Team-level exit incidence, schedule stability, employee feedback |
| Overtime above 20 hours/month: 55.6% exit incidence (n=435) vs 8.7% at 0–5 hours (n=870) | Investigate workload and staffing bottlenecks; pilot workload changes with comparison groups | Overtime hours, workload survey, retention and service quality |
| Lower engagement and manager support, longer promotion gaps associated with simulated exits | Review manager coaching, development opportunities and internal mobility | Engagement, manager support and internal-mobility rate |
| Logistic regression ranks simulated exits (holdout AUC 0.798) but misses 160/242 at threshold 0.50 | Avoid using flags for individual actions; test aggregate planning and threshold trade-offs using new validation data | Calibration, precision, recall, error disparity and business usefulness |

These are exploratory hypotheses. Associations were partly designed into the fictional data generating mechanism, and intervention effectiveness is not measured.

## Scenario planning (1,000 held-out employees only)

| Archetype | Employees | Expected simulated exits (sum of probabilities) | Actual simulated exits |
|---|---:|---:|---:|
| CFD broker | 348 | 77.0 | 77 |
| Forex-focused broker | 310 | 70.6 | 63 |
| iGaming operator | 342 | 91.4 | 102 |
| Total | 1,000 | 239.0 | 242 |

This comparison is a check of aggregate predictions within the same simulation, not a deployment forecast.

## Proposed governance gates

1. **Data readiness:** confirm purpose, privacy requirements, access controls, actual exit definitions, historical snapshots, missingness and representativeness. Use minimized data and aggregate reporting.
2. **Validation:** test on later time periods and different operating entities; check calibration, stability and subgroup error with adequate sample sizes and uncertainty intervals.
3. **Review:** include HR, data science, local legal/privacy specialists and workforce representatives as appropriate; establish oversight and challenge procedures.
4. **Pilot:** start with team-wide interventions and measured outcomes. Do not automate individual employment actions.
5. **Monitor:** track retention, fairness and model drift. Pause if data quality or impact deteriorates.

No intervention effect, ROI, cost savings or real-industry benchmarks are claimed.
