# Insider Threat Detection Final Project

![Project](https://img.shields.io/badge/Project-University%20Final%20Project-blue)
![Focus](https://img.shields.io/badge/Focus-Insider%20Threat%20Detection-green)
![Methods](https://img.shields.io/badge/ML-Isolation%20Forest%20%7C%20Random%20Forest-orange)
![Status](https://img.shields.io/badge/Submitted-05%2F05%2F2025-brightgreen)

University final-year cybersecurity project focused on detecting insider-threat behaviour from user activity patterns using machine learning.

The project was submitted on **05/05/2025** as part of the BSc Cyber Security final project work at Anglia Ruskin University.

## Screenshot Evidence

| Anomaly detection | Feature importance | Confusion matrix |
| --- | --- | --- |
| ![Isolation Forest anomaly plot](docs/screenshots/anomaly_plot.png) | ![Random Forest feature importance](docs/screenshots/feature_importance.jpg) | ![Confusion matrix](docs/screenshots/confusion_matrix.jpg) |

## Employer Review

| Area | Evidence |
| --- | --- |
| Target roles | SOC Analyst, Cyber Security Analyst, Detection Analyst, Security Data Analyst |
| Core skills | Python, pandas, scikit-learn, anomaly detection, insider-threat modelling, security reporting |
| Security value | Converts user activity such as login counts, file access counts, hour, and day patterns into analyst-reviewable anomaly signals |
| Project maturity | Academic final project with cleaned GitHub code, sample data, screenshots, tests, and documented limitations |

## What This Project Shows

- How behavioural analytics can support insider-threat detection.
- How unsupervised learning can flag unusual user sessions.
- How supervised learning can identify important behavioural features.
- How model outputs can be explained visually for analyst review.
- How to discuss limitations, false positives, ethics, and privacy in security monitoring.

## Project Structure

```text
insider-threat-detection-final-project/
  data/
    sample_user_activity.csv
  docs/
    PROJECT_SUMMARY.md
    SAMPLE_ANALYST_REPORT.md
    MODEL_CARD.md
    ETHICS_AND_LIMITATIONS.md
    screenshots/
  src/
    insider_threat_detection/
      detector.py
      plots.py
      cli.py
  tests/
    test_detector.py
```

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
python -m insider_threat_detection.cli --input data/sample_user_activity.csv --output results
python -m unittest discover -s tests -v
```

The CLI trains a small Isolation Forest model against the sample user-activity data and writes:

- `results/scored_sessions.csv`
- `results/anomaly_plot.png`

For an example of how the model output can be converted into SOC-style notes, see [docs/SAMPLE_ANALYST_REPORT.md](docs/SAMPLE_ANALYST_REPORT.md).

## Dataset Note

The original university research discussed the CERT Insider Threat Dataset and simulated behavioural records. This GitHub version uses a small sanitized sample dataset for demonstration. It does not include private university documents, personal information, real employee data, or raw sensitive logs.

## Responsible Use

This project is defensive and educational. Insider-threat monitoring has privacy and fairness implications, so any real deployment would need clear policy, proportional monitoring, legal review, and analyst validation before action is taken.

## Related Portfolio Context

This final project fits alongside my other defensive cybersecurity projects:

- Sentinel SOC Dashboard
- Splunk Detection Lab
- Microsoft Sentinel SIEM Lab
- Azure Security Posture Reviewer
- Cloud IAM Risk Analyzer
