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
flowchart TB
    subgraph LAB["VirtualBox Lab Environment"]
        W["Windows Management Host<br/>192.168.56.1"]
        K["Kali Linux<br/>192.168.56.20"]
    end

    subgraph UBUNTU["Ubuntu Server — 192.168.56.10"]
        H["Monitored Ubuntu Host"]

        subgraph LOGS["Log Collection"]
            SSH["SSH Authentication"]
            SUDO["Sudo Activity"]
            UFW["UFW Firewall"]
            FIM["File Integrity Monitoring"]
        end

        subgraph DETECTION["Detection Engineering"]
            M["Wazuh Manager"]
            D["Custom Decoder<br/>7 Custom Detection Rules"]
            A["Security Alerts — alerts.json"]
        end

        subgraph SIEM["SIEM & Visualization"]
            FB["Filebeat"]
            IDX["Wazuh Indexer"]
            DASH["Custom SOC Dashboard"]
        end

        subgraph AUTO["Security Analysis Automation"]
            P["Python Analysis Pipeline"]
            TI["Local Threat Intelligence Feed"]
            R["Integrated Incident Report"]
            T["Attack Timeline"]
            S["Alert Summary"]
        end

        subgraph NOTIFY["Real-Time Notification"]
            N["Custom Telegram Integration"]
            DB["SQLite Deduplication"]
        end
    end

    TG["Telegram Bot API"]
    USER["SOC Analyst"]

    W -->|Administration| H
    K -->|Attack Simulation| H

    H --> SSH
    H --> SUDO
    H --> UFW
    H --> FIM

    SSH --> M
    SUDO --> M
    UFW --> M
    FIM --> M

    M --> D --> A

    A --> FB --> IDX --> DASH
    W -.->|HTTPS Access| DASH

    A -->|On-demand Analysis| P
    TI --> P
    P --> R
    P --> T
    P --> S

    A -->|Selected High Severity Alerts| N
    N <-->|Notification State| DB
    N --> TG --> USER

    DASH --> USER
    R --> USER

    classDef host fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef logging fill:#f1f5f9,stroke:#64748b,color:#0f172a
    classDef detection fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef siem fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef automation fill:#f3e8ff,stroke:#9333ea,color:#581c87
    classDef notification fill:#ffedd5,stroke:#ea580c,color:#7c2d12

    class W,K,H host
    class SSH,SUDO,UFW,FIM logging
    class M,D,A detection
    class FB,IDX,DASH siem
    class P,TI,R,T,S automation
    class N,DB,TG,USER notification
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
