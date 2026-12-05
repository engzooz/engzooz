<div align="center">

<img src="assets/header.svg" alt="Ziad Ayman, SOC Analyst in Training. Animated alert queue where alerts are closed as true positives." width="100%">

<br>

<a href="https://www.linkedin.com/in/engz00z/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="https://tryhackme.com/p/ENGZOOZ"><img src="https://img.shields.io/badge/TryHackMe-C11111?style=for-the-badge&logo=tryhackme&logoColor=white" alt="TryHackMe"></a>
<a href="https://github.com/engzooz"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white&labelColor=0d1117" alt="GitHub"></a>
<a href="mailto:ziad.ayman.shokry@gmail.com"><img src="https://img.shields.io/badge/Email-00C853?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>

<br><br>

<img src="https://img.shields.io/badge/Target_Role-SOC_Analyst_|_Incident_Response-00ff41?style=flat-square&labelColor=0a0e14" alt="Target role">
<img src="https://img.shields.io/badge/Focus-Blue_Team_|_DFIR_|_Threat_Hunting-367bf0?style=flat-square&labelColor=0a0e14" alt="Focus">
<img src="https://img.shields.io/badge/ICPC_MNU-Scientific_Committee_Head-7c3aed?style=flat-square&labelColor=0a0e14" alt="ICPC MNU">

<br><br>

[About](#about) &nbsp;|&nbsp; [Skills](#technical-arsenal) &nbsp;|&nbsp; [Projects](#proof-of-work-and-projects) &nbsp;|&nbsp; [CTFs](#ctf-competitions) &nbsp;|&nbsp; [Certifications](#certifications) &nbsp;|&nbsp; [Roadmap](#roadmap) &nbsp;|&nbsp; [Activity](#github-activity)

<br>

<img src="assets/kpi.svg" alt="90 SOC alerts closed, 100% true positive rate, 1 minute mean time to respond, TryHackMe top 1%, 2,300+ problems solved" width="100%">

<br>

<img src="assets/typing.svg" alt="Terminal: triage alerts, hunt IOCs, map to MITRE ATT&CK, build a SOC lab" width="100%">

</div>

<div align="center"><img src="assets/divider.svg" alt="" width="100%"></div>

## About

I am **Ziad Ayman**, a third-year **Computer Science (Cybersecurity)** undergraduate at **Minya National University** (Class of 2028) and **Head of the Scientific Committee at ICPC MNU Community**, focused on **SOC Operations, Alert Triage, DFIR, and Threat Hunting**.

My approach is **proof over claims**: building custom log-analysis tooling, investigating multi-stage alert scenarios, analyzing host, memory, disk and network telemetry, and competing in live CTFs to sharpen analytical speed under pressure.

> **Currently building:** a home **SOC and Detection Lab** combining **Microsoft Sentinel**, **Active Directory**, and **Sysmon** for telemetry ingestion, rule tuning, and adversary behavior detection.

<div align="center">
<img src="assets/workflow.svg" alt="SOC workflow: detect, triage, investigate, respond, report" width="100%">
</div>

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## Technical arsenal

<div align="center">
<img src="assets/ticker.svg" alt="Tools: Splunk, Wireshark, Nmap, Zeek, VirusTotal, CyberChef, PhishTool, MITRE ATT&CK, Sysmon" width="100%">
</div>

| Pillar | Tools, protocols and capabilities |
| --- | --- |
| **SIEM and detection engineering** | Splunk (SPL queries, dashboards, correlation), Python SIEM log tooling *(SIEMSight)*, brute-force and SYN/FIN scan detection, alert triage |
| **Network and packet analysis** | Nmap (OS detection, NSE scripts, stealth scans), Wireshark (PCAP inspection, HTTP credential capture, DNS tunneling detection) |
| **Threat triage and CTI** | VirusTotal, CyberChef, PhishTool, Windows Event Viewer, phishing investigation, MITRE ATT&CK mapping, IOC extraction |
| **DFIR and threat hunting** | Windows Event Logs (*Handbook for the Recently Compromised*), email and endpoint forensics (*The Waiting Room*), memory forensics (*Day-O*), Zeek log hunting (*Strange & Unusual Activity*), Linux disk forensics (*Dead Endpoint*) |
| **Offensive and CTF foundations** | Reverse engineering, OSINT, DFIR, cryptography, SQLi to privilege escalation, Burp Suite, Hydra, Dirbuster *(lab practice)* |
| **Platforms and programming** | Kali Linux, Ubuntu, Windows, Python, C++, C#, SQL, HTML, CSS, JavaScript |

<div align="center">

<img src="https://img.shields.io/badge/Splunk-65A637?style=flat-square&logo=splunk&logoColor=white&labelColor=0a0e14" alt="Splunk">
<img src="https://img.shields.io/badge/Wireshark-1679A7?style=flat-square&logo=wireshark&logoColor=white&labelColor=0a0e14" alt="Wireshark">
<img src="https://img.shields.io/badge/Nmap-367BF0?style=flat-square&logo=nmap&logoColor=white&labelColor=0a0e14" alt="Nmap">
<img src="https://img.shields.io/badge/MITRE%20ATT%26CK-C8102E?style=flat-square&labelColor=0a0e14" alt="MITRE ATT&CK">
<img src="https://img.shields.io/badge/VirusTotal-394EFF?style=flat-square&logo=virustotal&logoColor=white&labelColor=0a0e14" alt="VirusTotal">
<img src="https://img.shields.io/badge/CyberChef-0088CC?style=flat-square&labelColor=0a0e14" alt="CyberChef">
<img src="https://img.shields.io/badge/Kali%20Linux-557C94?style=flat-square&logo=kalilinux&logoColor=white&labelColor=0a0e14" alt="Kali Linux">
<img src="https://img.shields.io/badge/Ubuntu-E95420?style=flat-square&logo=ubuntu&logoColor=white&labelColor=0a0e14" alt="Ubuntu">
<img src="https://img.shields.io/badge/Windows-0078D4?style=flat-square&logo=windows&logoColor=white&labelColor=0a0e14" alt="Windows">

<img src="https://skillicons.dev/icons?i=cpp,python,cs,js,html,css,git,vscode,linux&perline=9&theme=dark" alt="Programming languages and tools">

</div>

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## Proof of work and projects

### TryHackMe SOC Simulator *(5 end-to-end scenarios)*

- Resolved **90 alerts** with a **100% true positive rate** and a **1-minute MTTR** (vs. 4-minute platform average).
- Traced *Phishing Unfolding* across **35 alerts** from initial lure to data exfiltration, pinpointing **T1003 (Credential Dumping)** within a **9-minute dwell time**.
- Produced structured incident timelines, IOCs, MITRE ATT&CK mappings, and containment and remediation steps.
- `Alert Triage` `MITRE ATT&CK` `Incident Response` `IOC Extraction`

### SIEMSight: Python SIEM log analysis tool

- Developed a **Python**-based log-analysis tool to parse security logs and streamline triage and investigation workflows.
- Featured in the **HackoSquad Cyber Week 2026 Project Showcase**.
- `Python` `SIEM` `Log Analysis` `Detection Support`

### Splunk and network traffic detection lab

- Deployed **Splunk** in a virtualized Linux environment to aggregate logs, write search queries, and build triage dashboards.
- Correlated **Nmap** scan traffic with **Wireshark** PCAPs to detect SYN/FIN scans, HTTP credential exposure, and DNS tunneling patterns.
- `Splunk` `Nmap` `Wireshark` `PCAP Forensics`

### OverTheWire Bandit *(34/34 levels)* and algorithmic problem-solving

- Completed all **34 Bandit levels**, covering Linux CLI operations, SSH workflows, permissions, log and text filtering, and core security concepts.
- Built a modular **C++** competitive-programming library (graphs, trees, dynamic programming) backed by **2,300+** solved problems on Codeforces and HackerRank.
- `Linux` `SSH` `C++` `Algorithms & Data Structures`

<details>
<summary><b>Investigation notes and technical writeups</b> <i>(methodology and lessons, no flags or credentials)</i></summary>

<br>

- Phishing Unfolding: End-to-End SOC Investigation
- Credential Dumping (`T1003`) Detection and Response
- Handbook for the Recently Compromised: Windows Event Log Intrusion Trace
- The Waiting Room: Suspicious Attachment and Workstation Evidence Analysis
- Day-O: Memory Forensics and Malware Process Trace
- Strange & Unusual Activity: Zeek Log Threat Hunting
- Dead Endpoint: Linux Disk Forensics and Encrypted/Locked Image Recovery
- DNS Tunneling and HTTP Credential Capture via Wireshark / Nmap
- OverTheWire Bandit Walkthrough (Levels 0-34) and Splunk Brute-Force Dashboard

</details>

Full repository list: **[github.com/engzooz](https://github.com/engzooz?tab=repositories)**

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## CTF competitions

| Competition | Result and technical scope | Date |
| --- | --- | --- |
| **RedReaper Qualification 2026** | Team *We Will Never Give Up*, **rank #114 / 369** globally, **1,510 pts**, **16 flags** *(Reverse 5, OSINT 4, Misc 3, DFIR 2, Crypto 1, Welcome 1)* | 27 Nov 2026 |
| **TryHackMe "Downtime"** *(team)* | Certificate `THM-UM2NXOHT7Q`, team *404 found us* (**rank #401**), alert triage, threat hunting, forensics and incident response | 28 Oct 2026 |
| **Demon Warrior** *(challenge)* | Full exploit-to-root chain solved: **SQLi, privilege escalation to root, final decryption** | Oct 2026 |
| **H7CTF 2026** | Certificate `H7CTF26 - FUZD-GE98-T6GM`, international Capture The Flag competition | 26-27 Sep 2026 |
| **LUN4R CTF 2026 Qualifiers** | Organized by ROOT RIET, international CTF qualifier participation | 20 Sep 2026 |
| **NULL ORIGIN CTF 2026** | Certificate `NO-2026-8806C4`, international 24h CTF by CYBERHX with INE, OffSec, Unstop, Render and Altered Security | 19 Sep 2026 |

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## Certifications

| Credential | Issuer | Date |
| --- | --- | --- |
| **HCIA-Security V4.0 Course** *(code: `EBG20261008002320`)* | Huawei ICT Academy | 08 Oct 2026 |
| **Cybersecurity Defense Analyst Career Path** *(verified)* | Cisco Networking Academy | Sep 2026 |
| **NSE 3: Certified in Cybersecurity** *(ID: `6135859608ZA`, valid until 03 Sep 2028)* | Fortinet Training Institute | 03 Sep 2026 |
| **Certified Cybersecurity Foundations (CORE)** | Hackviser | Jul 2026 |
| **Foundation Level Threat Intelligence Analyst (CTI 101)** | ARCX | Jun 2026 |
| **Introduction to the Threat Landscape 3.0** | Fortinet Training Institute | Jun 2026 |
| **Ubuntu Linux Essentials** | ITI | Apr 2026 |
| **Cybersecurity Fundamentals** *(Credly verified)* | IBM SkillsBuild | Mar 2026 |
| **Introduction to Cybersecurity** | Cisco Networking Academy | Nov 2025 |

**Additional credentials and bootcamps:** CyManabu 2-Hour Cybersecurity Bootcamp, HP LIFE Cybersecurity Awareness, HackerRank Problem Solving (Intermediate) and C# (Basic), AI Literacy (MCIT and Microsoft), Python Basics and HTML/CSS (ITI)

<details>
<summary><b>Certificate gallery</b></summary>

<br>

<!--CERTS:START-->
_Add your certificate files to the `certificate/` folder and this gallery fills itself._
<!--CERTS:END-->

</details>

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## Experience and leadership

- **TryHackMe: hands-on labs and SOC simulations** *(Oct 2025 - present)*
  - **Top 1%** globally, Sapphire League, capability score **64**, **5,509** platform events in the last year, **45-day** longest streak, **200+ rooms**, **30+ badges** *(Advent of Cyber 2021-2024, SOC Simulator, Hacker Holidays 2026)*.
- **ICPC MNU Community: Head of Scientific Committee, mentor and problem setter** *(2024 - present)*
  - Leading scientific committee activities, mentoring students in algorithms and data structures, and crafting contest problems with edge-case test suites.
- **Remote cybersecurity internships and bootcamps** *(2026)*
  - **Progree** *(5 Nov - 5 Dec 2026, ID: `B10/10`)*, **CodeAlpha** *(20 Apr - 20 May 2026)*, **CyManabu** Cybersecurity Bootcamp.
- **Honors and awards**
  - **Learner Achievement Award**, Cisco Learn-A-Thon 2026
  - **Honorable Mention**, ECPC Qualifications *(Aug 2025)*

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>


## Roadmap

<div align="center">
<img src="assets/roadmap.svg" alt="In progress: Microsoft Sentinel and KQL, Active Directory lab, Sysmon and Sigma rules. Target: SOC Analyst or Threat Hunter role" width="100%">
</div>

<details>
<summary><b>Completed milestones</b></summary>

<br>

- [x] Cisco and IBM Cybersecurity Foundations
- [x] Fortinet NSE 3 and Huawei HCIA-Security V4.0 Course
- [x] Cisco Cybersecurity Defense Analyst Career Path
- [x] TryHackMe Top 1%, Splunk lab, SOC Simulator (90 alerts)
- [x] RedReaper Qualification 2026 (rank #114 / 369) and TryHackMe "Downtime"

</details>

<div align="center">
<img src="assets/divider.svg" alt="" width="100%">
</div>

## GitHub activity

<div align="center">

<img src="https://raw.githubusercontent.com/engzooz/engzooz/output/github-contribution-grid-snake.svg" alt="GitHub contribution snake" width="100%">

<br>

<img src="assets/github-stats.svg" alt="GitHub activity" width="49%">
<img src="assets/top-langs.svg" alt="Top languages" width="49%">

<br><br>

<a href="https://tryhackme.com/p/ENGZOOZ"><img src="https://cdn-images.tryhackme.com/public-profile/ENGZOOZ/badge-dark-70c39aeac24e.png" alt="ENGZOOZ's TryHackMe badge." width="400"></a>

<br><br>

<sub><i>"Security isn't about preventing every intrusion. It's about detecting, understanding, and responding faster than the adversary."</i></sub>

</div>
