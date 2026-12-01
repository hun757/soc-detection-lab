# SOC Detection & Incident Response Lab

A hands-on SOC home lab demonstrating detection engineering,
security monitoring, threat analysis, security automation,
and incident response using Wazuh and Linux.

## Project Overview

This project simulates a Security Operations Centre (SOC)
environment where security events are generated, detected,
analysed, investigated, and contained within an authorised
virtual lab.

## System Architecture

```mermaid
flowchart TD
    W["Windows Management Host<br/>192.168.56.1"]
    K["Kali Linux<br/>192.168.56.20<br/>Nmap · Hydra"]

    W -->|SSH Management · TCP 22| U
    K -->|Attack Simulation| U

    U["Ubuntu Server 24.04 LTS<br/>192.168.56.10<br/>VirtualBox Host-Only · enp0s8"]

    U --> L["Security Logs<br/>SSH · Sudo · UFW<br/>Systemd Journald"]
    U --> FIM["File Integrity Monitoring<br/>/opt/soc-lab/critical.conf"]

    L --> M["Wazuh Manager v4.14.11"]
    FIM --> M

    M --> C["Detection Engineering<br/>7 Custom Rules · UFW Decoder<br/>MITRE ATT&CK"]

    C --> A["Security Alerts<br/>alerts.json"]

    A --> F["Filebeat"]
    F --> I["Wazuh Indexer"]
    I --> D["SOC Dashboard<br/>HTTPS · TCP 443"]

    A -->|On-demand| P["Python Automation"]
    P --> E["Attack Timeline<br/>IP Threat Intelligence"]
    E --> R["Integrated Incident Report"]

    A -->|Selected High Severity Alerts| N["Custom Telegram Integration"]
    N --> S["Python Notifier<br/>SQLite Deduplication"]
    S --> T["Telegram Security Alert"]

```

## Technology Stack

- VirtualBox
- Ubuntu Server
- Kali Linux
- Wazuh SIEM
- Python
- Bash
- XML and Regular Expressions
- UFW Firewall
- Nmap and Hydra
- SQLite
- Telegram Bot API
- MITRE ATT&CK

## Network Configuration

| Host | IP Address | Role |
|---|---|---|
| Windows | 192.168.56.1 | Management |
| Ubuntu | 192.168.56.10 | SIEM and Target Server |
| Kali Linux | 192.168.56.20 | Attack Simulation |

## Key Features

- Seven custom Wazuh detection rules
- Custom firewall log decoder
- SSH authentication monitoring
- Event correlation
- Privileged command detection
- Real-time file integrity monitoring
- Automated security alert analysis
- IP threat intelligence enrichment
- Attack timeline generation
- Integrated incident report generation
- Real-time Telegram notifications
- SQLite-based notification deduplication
- Custom SOC dashboard
- Incident containment and recovery

## Custom Detection Rules

| Rule ID | Detection | Level |
|---|---|---:|
| 100101 | Suspicious SSH Login | 10 |
| 100102 | SSH Brute Force | 12 |
| 100103 | Login After Suspected Brute Force | 13 |
| 100104 | Root Shell Execution | 10 |
| 100105 | Critical File Modification | 12 |
| 100106 | Suspected Port Scanning | 10 |
| 100110 | Firewall Block Event | 3 |

## MITRE ATT&CK Coverage

| Technique | Description |
|---|---|
| T1046 | Network Service Discovery |
| T1110 | Brute Force |
| T1078 | Valid Accounts |
| T1548.003 | Sudo and Sudo Caching |

## Attack Simulation

Five controlled attack scenarios were implemented using
Bash scripts on Kali Linux to validate the custom Wazuh
detection rules.

### Prerequisites

- Kali Linux: 192.168.56.20
- Ubuntu Server: 192.168.56.10
- VirtualBox Host-Only Network
- Nmap, Hydra and OpenSSH
- Configured Wazuh detection rules
- Authorised test account with appropriate permissions

### Execution

Run the following commands on Kali Linux.

```bash
cd ~/soc-detection-lab/attack-simulation
```

| Scenario | Command | Expected Rule |
|---|---|---|
| Port Scanning | `bash port_scan.sh --run` | 100106 |
| SSH Brute Force | `bash ssh_brute_force.sh --run` | 100102 |
| Suspicious SSH Login | `bash suspicious_login.sh --run` | 100101 / 100103 |
| Privilege Escalation | `bash privilege_escalation.sh --run` | 100104 |
| Critical File Modification | `bash file_modification.sh --run` | 100105 |

### Safety Controls

- Dry-run mode is enabled by default.
- The `--run` argument is required for actual execution.
- Scripts verify the lab network interface and source IP.
- Brute-force testing uses dummy passwords and an invalid test account.
- Credentials are not embedded in the scripts.
- All simulations are restricted to the authorised virtual lab.

### Detection Workflow

1. Execute a simulation from Kali Linux.
2. Collect security events on Ubuntu Server.
3. Detect suspicious activity using Wazuh.
4. Review alerts on the SOC dashboard.
5. Receive Telegram notifications for selected high-severity alerts.
6. Generate an integrated incident analysis report.

## Validation Results

The initial end-to-end validation generated 19 custom
security alerts across all seven custom detection rules.

| Severity | Alerts |
|---|---:|
| Critical | 0 |
| High | 5 |
| Medium | 5 |
| Low | 9 |
| Total | 19 |

The Wazuh dashboard and Python-generated analysis report
produced matching alert counts.

## Project Demonstration

### SOC Detection Dashboard

Custom Wazuh dashboard displaying 19 security alerts
across seven detection rules.

![SOC Dashboard](screenshots/dashboard-overview.png)

### Real-Time Telegram Notifications

Automated security notifications with severity, MITRE ATT&CK
mapping, timestamps and recommended investigation actions.

![Telegram Alert](screenshots/telegram-alerts.png)

### Automated Incident Analysis

Python-generated report combining alert analysis, severity
classification, IP enrichment and attack timeline reconstruction.

![Analysis Report](screenshots/analysis-report.png)
## Security Automation

The Python automation pipeline filters Wazuh alerts,
classifies severity, generates attack timelines, enriches
IP addresses and produces an integrated analysis report.

Example:

```bash
cd automation
bash run_analysis.sh --minutes 30
```

Generated outputs:

- alert_summary.txt
- attack_timeline.csv
- ip_enrichment.txt
- incident_report.md

This requires access to the locally configured Wazuh
alert log and the project's supporting files.

## Real-Time Notifications

Telegram notifications are automatically generated for
selected high-severity detection rules.

- SSH Brute Force
- Login After Suspected Brute Force
- Critical File Modification

Notifications include severity, detection details,
timestamps, affected hosts or files, MITRE ATT&CK
information where available, and recommended actions.

## Incident Response

The lab demonstrates a complete investigation workflow:

1. Detection
2. Alert triage
3. Log investigation
4. Timeline reconstruction
5. Containment using UFW
6. Recovery
7. Incident documentation

[Read the Incident Response Report](docs/incident-response-report.md)

[View the Initial Validation Report](evidence/phase9-test/incident_report.md)


## Disclaimer

This project is designed exclusively for educational
purposes and authorised security testing within a
controlled virtual lab.

## Author

Jeonghun Park

Cyber Security Student — Macquarie University, Australia
