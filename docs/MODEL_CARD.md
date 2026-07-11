# Model Card

## Intended Use

Educational demonstration of insider-threat anomaly detection for a cybersecurity portfolio and university final project.

## Not Intended For

- Production employee monitoring.
- Automated disciplinary decisions.
- Processing real personal data without legal, ethical, and organisational approval.

## Input Features

- `hour`
- `day_of_week`
- `login_count`
- `file_access_count`
- `email_count`
- `role_risk_score`

## Models

| Model | Purpose |
| --- | --- |
| Isolation Forest | Flag unusual user sessions without relying on labels |
| Random Forest | Estimate which features influence labelled threat classification |

## Key Limitations

- Small GitHub sample data is for demonstration only.
- Real insider-threat detection requires richer context and careful baselining.
- Anomalies are not automatically malicious.
- Model outputs require analyst review and business context.

## Analyst Review Guidance

Sessions flagged for review should be investigated with:

- user role and business justification
- recent ticket/change activity
- file sensitivity
- time and location context
- historical baseline for that user/team
- false-positive explanations
