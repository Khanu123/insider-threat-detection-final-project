# Insider Threat Detection Final Project

![Project](https://img.shields.io/badge/Project-University%20Final%20Project-blue)
![Focus](https://img.shields.io/badge/Focus-Insider%20Threat%20Detection-green)
![Methods](https://img.shields.io/badge/ML-Isolation%20Forest%20%7C%20Random%20Forest-orange)
![Status](https://img.shields.io/badge/Submitted-05%2F05%2F2025-brightgreen)

University final-year cybersecurity project focused on detecting insider-threat behaviour from user activity patterns using machine learning.

The project was submitted on **05/05/2025** as part of the BSc Cyber Security final project work at Anglia Ruskin University.

## Screenshot Evidence

| Analyst prioritisation | Feature importance | Confusion matrix |
| --- | --- | --- |
| ![Isolation Forest analyst queue](docs/screenshots/anomaly_plot.png) | ![Random Forest feature importance](docs/screenshots/feature_importance.png) | ![Illustrative confusion matrix](docs/screenshots/confusion_matrix.png) |

All three screenshots are reproducible from `data/sample_user_activity.csv` by running the CLI. The anomaly view is the primary operational output; the supervised plots are explicitly labelled as small synthetic demonstrations rather than performance claims.

## Employer Review

| Area | Evidence |
| --- | --- |
| Target roles | SOC Analyst, Cyber Security Analyst, Detection Analyst, Security Data Analyst |
| Core skills | Python, pandas, scikit-learn, anomaly detection, insider-threat modelling, security reporting |
| Security value | Converts user activity into a prioritised analyst queue with anomaly scores, relative risk scores, and plain-language contributing factors |
| Project maturity | Academic final project with reproducible sample data, CLI artifacts, screenshots, tests, model documentation, and explicit operational limitations |

## What This Project Shows

- How behavioural analytics can support insider-threat detection.
- How unsupervised learning can flag unusual user sessions.
- How to rank flagged sessions for analyst review without presenting anomalies as proof of malicious intent.
- How to add plain-language context explaining which behavioural features contributed to each review item.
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
- `results/analyst_review_queue.csv`
- `results/anomaly_plot.png`
- `results/feature_importance.png`
- `results/confusion_matrix.png`
- `results/run_summary.json`

Example CLI summary:

```text
Sessions scored: 15
Sessions requiring analyst review: 3
Review order: S015, S014, S012
```

For an example of how the model output can be converted into SOC-style notes, see [docs/SAMPLE_ANALYST_REPORT.md](docs/SAMPLE_ANALYST_REPORT.md).

## Dataset Note

The original university research discussed the CERT Insider Threat Dataset and simulated behavioural records. This GitHub version uses a small sanitized sample dataset for demonstration. The published screenshots are generated from that sample so the repository can be reproduced end to end. It does not include private university documents, personal information, real employee data, or raw sensitive logs.

## Responsible Use

This project is defensive and educational. Insider-threat monitoring has privacy and fairness implications, so any real deployment would need clear policy, proportional monitoring, legal review, and analyst validation before action is taken.

## Related Portfolio Context

This final project fits alongside my other defensive cybersecurity projects:

- Sentinel SOC Dashboard
- Splunk Detection Lab
- Microsoft Sentinel SIEM Lab
- Azure Security Posture Reviewer
- Cloud IAM Risk Analyzer
