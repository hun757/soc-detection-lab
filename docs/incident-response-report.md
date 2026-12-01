# Incident Response Report — INC-001

## 1. Executive Summary

A controlled multi-stage attack simulation was conducted
on 1 December 2026 within an authorised SOC home lab.

The simulation involved network reconnaissance, repeated
SSH authentication failures, successful SSH authentication,
privileged shell execution and critical file modification.

The Wazuh SIEM successfully detected the simulated activity
using custom detection rules and event correlation.

## 2. Incident Details

- Incident ID: INC-001
- Incident Type: Suspected SSH Compromise
- Severity: High
- Source IP: 192.168.56.20
- Destination IP: 192.168.56.10
- Target System: Ubuntu Server
- Classification: True Positive — Authorised Simulation

## 3. Investigation Timeline (UTC)

| Time | Event | Rule ID |
|---|---|---|
| 04:40:24 | Suspected port scanning | 100106 |
| 04:43:24 | SSH brute force | 100102 |
| 04:44:50 | Login after brute force | 100103 |
| 04:46:33 | Correlated SSH login | 100103 |
| 04:48:22 | Correlated SSH login | 100103 |
| 04:50:06 | Suspicious SSH login | 100101 |
| 04:50:52 | Privileged shell execution | 100104 |
| 04:51:51 | Critical file modification | 100105 |

## 4. Detection Results

The initial integrated validation produced 19 custom alerts.

- Critical: 0
- High: 5
- Medium: 5
- Low: 9

All seven custom detection rules generated alerts during
the validation exercise.

## 5. Investigation Findings

SSH authentication logs revealed nine failed password
attempts against a nonexistent test account, followed by
six successful SSH logins using an authorised lab account.

Sudo logs confirmed execution of a root shell and a command
that appended test content to the monitored configuration file.

File Integrity Monitoring identified changes to file size,
modification time, MD5, SHA-1 and SHA-256 hashes.

## 6. MITRE ATT&CK Mapping

- T1046: Network Service Discovery
- T1110: Brute Force
- T1078: Valid Accounts
- T1548.003: Sudo and Sudo Caching

## 7. Containment

A temporary UFW rule was implemented to block new SSH
connections from the simulation host.

The connection timeout and firewall block logs confirmed
that the containment rule was effective.

## 8. Recovery

The temporary firewall rule was removed after testing.
Subsequent SSH authentication and security monitoring
confirmed that the lab remained operational.

## 9. Impact Assessment

No actual credential theft or unauthorised compromise
was established.

All activity was conducted within an authorised lab
using controlled simulation scripts.

## 10. Lessons Learned

- Event correlation provides greater context than
  individual security alerts.
- Source IP correlation does not prove account compromise.
- Firewall log rate limiting may affect detection coverage.
- Sudo and FIM events may not contain source IP information.
- Severity-based notifications help reduce alert fatigue.
- Automated reports require human analyst validation.

## 11. Conclusion

The project demonstrated an integrated SOC workflow
covering log collection, detection engineering, alert
triage, threat enrichment, automated notification,
incident investigation, containment and recovery.

Incident Status: Closed — Authorised Simulation
