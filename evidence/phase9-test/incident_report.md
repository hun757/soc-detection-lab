# SOC Integrated Analysis Report

## 1. Executive Summary

- Generated: 2026-12-01T04:52:50.661108+00:00
- Total alerts: 19
- Highest level: 13
- Severity: High
- Status: Pending analyst review
- First event: 2026-12-01T04:40:22.616+00:00
- Last event: 2026-12-01T04:51:51.249+00:00

## 2. Severity Distribution

- Critical: 0
- High: 5
- Medium: 5
- Low: 9

## 3. Detection Summary

- Rule 100101: 3 alerts
- Rule 100102: 1 alerts
- Rule 100103: 3 alerts
- Rule 100104: 1 alerts
- Rule 100105: 1 alerts
- Rule 100106: 1 alerts
- Rule 100110: 9 alerts

## 4. Threat Intelligence

- Feed entries: 1
- 192.168.56.10 : Ubuntu SIEM Server
- 192.168.56.20 : Kali Simulation Host

## 5. Affected Files

- /opt/soc-lab/critical.conf

## 6. Recent Event Timeline

- 2026-12-01T04:40:24.618+00:00 | Level 10 | SOC Lab: Suspected port scanning from 192.168.56.20.
- 2026-12-01T04:43:24.389+00:00 | Level 12 | SOC Lab: SSH brute force from unapproved management IP.
- 2026-12-01T04:44:50.653+00:00 | Level 13 | SOC Lab: SSH login success after suspected brute force.
- 2026-12-01T04:46:33.556+00:00 | Level 13 | SOC Lab: SSH login success after suspected brute force.
- 2026-12-01T04:48:22.009+00:00 | Level 13 | SOC Lab: SSH login success after suspected brute force.
- 2026-12-01T04:50:06.251+00:00 | Level 10 | SOC Lab: SSH login from unapproved management IP.
- 2026-12-01T04:50:40.290+00:00 | Level 10 | SOC Lab: SSH login from unapproved management IP.
- 2026-12-01T04:50:52.316+00:00 | Level 10 | SOC Lab: Root shell launched through sudo.
- 2026-12-01T04:51:48.425+00:00 | Level 10 | SOC Lab: SSH login from unapproved management IP.
- 2026-12-01T04:51:51.249+00:00 | Level 12 | SOC Lab: Critical file modified - /opt/soc-lab/critical.conf

## 7. Recommended Investigation

- Verify whether the SSH login was authorised.
- Investigate repeated SSH authentication failures.
- Investigate login success following suspected brute force.
- Review privileged commands and user activity.
- Inspect modified files and compare with trusted versions.
- Review firewall logs and suspected scanning activity.
- Review blocked network connections.

## 8. Supporting Evidence

- results/alert_summary.txt
- results/attack_timeline.csv
- results/ip_enrichment.txt
