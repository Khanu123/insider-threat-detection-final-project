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

The highest-risk sessions show activity outside normal working patterns, including late-hour usage, elevated login counts, high file-access counts, and increased role-risk scores. These signals do not prove malicious activity on their own, but they are useful for prioritising analyst review.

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

Anomaly detection should not be used as a standalone disciplinary or legal decision tool. It is best used as a prioritisation layer that helps analysts decide what to investigate first.
