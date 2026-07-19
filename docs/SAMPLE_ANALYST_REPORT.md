# Sample Analyst Report

## Project

Insider Threat Detection Final Project  
Submission date: 05/05/2025

## Scope

This sample report demonstrates how the model output can be translated into a concise SOC-style triage note. The data used here is synthetic and sanitized.

## Detection Summary

| Metric | Value |
| --- | --- |
| Sessions reviewed | 15 |
| Sessions flagged for analyst review | 3 |
| Detection method | Isolation Forest anomaly detection |
| Supporting model | Random Forest feature importance |

## Review Findings

The reproducible portfolio run flags the following sessions. The relative risk score ranks the review queue; it is not a probability of malicious activity.

| Priority | Session | User | Relative risk | Contributing behavioural signals |
| --- | --- | --- | ---: | --- |
| High | S015 | U015 | 100.0 | File-access volume 121; login volume 9; role-risk score 5 |
| High | S014 | U014 | 90.5 | Email volume 18; file-access volume 53; activity hour 19 |
| High | S012 | U012 | 84.5 | Email volume 22; file-access volume 44; activity hour 18 |

These signals do not prove malicious activity. They indicate sessions that should be correlated with identity, endpoint, file-sensitivity, change-ticket, and business-context evidence.

## Demonstration Label Check

The synthetic file includes labels for illustration, but Isolation Forest does not use them during training. In this small run, only S015 overlaps the four threat-like labels, while S012 and S014 are flagged despite normal labels. That mismatch is useful evidence of false-positive and false-negative risk; it is why the project presents anomaly detection as a prioritisation aid, not a standalone detection verdict.

## Analyst Questions

- Was the user expected to work at this time?
- Were the accessed files related to the user's normal role?
- Did the user recently change teams, privileges, or devices?
- Is there matching evidence from endpoint, identity, email, or VPN logs?

## Recommended Triage Actions

1. Correlate the flagged sessions with authentication and endpoint logs.
2. Check whether the file-access spike matches an approved business task.
3. Review recent privilege changes for the affected user account.
4. Document the analyst decision as confirmed benign, suspicious, or requiring escalation.

## Limitations

This run is based on 15 synthetic sessions and a configured contamination rate of 0.2. It is not a performance benchmark. Anomaly detection should not be used as a standalone disciplinary, employment, or legal decision tool. It is best used as a prioritisation layer that helps analysts decide what to investigate first.
