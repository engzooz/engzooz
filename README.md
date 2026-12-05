<div align="center">

<img src="./assets/hero.svg" width="100%" alt="Ziad Ayman, SOC analyst in training. Blue-team student focused on alert triage, DFIR, threat hunting and detection."/>

<a href="https://www.linkedin.com/in/engzooz/"><img src="./assets/btn-linkedin.svg" height="40" alt="LinkedIn"/></a>
<a href="mailto:ziad.ayman.shokry@gmail.com"><img src="./assets/btn-email.svg" height="40" alt="Email"/></a>
<a href="https://tryhackme.com/p/ENGZOOZ"><img src="./assets/btn-tryhackme.svg" height="40" alt="TryHackMe profile"/></a>

<br/><br/>

<a href="#coverage">Coverage</a> | <a href="#tools">Tools</a> | <a href="#projects">Projects</a> | <a href="#ctfs">CTFs</a> | <a href="#certifications">Certifications</a> | <a href="#experience">Experience</a>

</div>

<br/>

I'm a third-year Computer Science (Cybersecurity) student at Minya National University (class of 2028) and head of the scientific committee at the ICPC MNU Community. I focus on SOC operations, alert triage, DFIR and threat hunting, and I'm looking for a **SOC analyst or cybersecurity internship**.

My approach is proof over claims: building log-analysis tooling, investigating multi-stage alert scenarios, analyzing host, memory, disk and network evidence, and competing in live CTFs to sharpen my speed under pressure. Right now I'm building a home SOC and detection lab with Microsoft Sentinel, Active Directory and Sysmon.

<br/>

<a name="coverage"></a>
<img src="./assets/h-coverage.svg" width="100%" alt="Detection coverage"/>
<img src="./assets/attack-map.svg" width="100%" alt="MITRE ATT&CK coverage map. Investigated in the SOC Simulator: T1566 Phishing and T1003 OS Credential Dumping. Detected or analyzed in labs: T1110 Brute Force, T1040 Network Sniffing, T1046 Network Service Discovery, T1071.004 DNS, T1027 Obfuscated Files. Practiced in CTFs: T1190 Exploit Public-Facing Application."/>

<details>
<summary>Technique list with the work behind each one</summary>
<br/>

| Technique | Where I worked it |
|---|---|
| T1566 Phishing | SOC Simulator, *Phishing Unfolding*: 35 alerts from the phishing email to exfiltration |
| T1003 OS Credential Dumping | Identified as the primary technique in *Phishing Unfolding* |
| T1110 Brute Force | Splunk lab: brute-force patterns and a prioritization dashboard |
| T1040 Network Sniffing | Wireshark: HTTP credential capture |
| T1046 Network Service Discovery | Nmap sweeps correlated with firewall PCAPs to catch SYN/FIN scans |
| T1071.004 Application Layer Protocol: DNS | Wireshark: DNS tunneling investigation |
| T1027 Obfuscated Files or Information | CyberChef: decoding malicious artifacts |
| T1190 Exploit Public-Facing Application | Demon Warrior CTF: SQL injection |

</details>

<br/>

<a name="tools"></a>
<img src="./assets/h-tools.svg" width="100%" alt="Tools and skills"/>
<img src="./assets/tools.svg" width="100%" alt="Detection and SIEM: Splunk, SPL, dashboards, event correlation, alert triage, Python log tooling. Network: Nmap, Wireshark. Investigation: VirusTotal, CyberChef, PhishTool, Windows Event Viewer. DFIR: Windows event logs, email and endpoint forensics, memory forensics, Zeek, Linux disk forensics. CTF: reverse engineering, OSINT, crypto, SQL injection, Burp Suite, Hydra. Code: Linux, Windows, Python, C++, C#, SQL, HTML/CSS/JS, Git."/>

<br/>

<a name="projects"></a>
<img src="./assets/h-projects.svg" width="100%" alt="Projects"/>

<p align="center">
<img src="./assets/proj-soc.svg" width="49%" alt="SOC Simulator: 90 alerts closed, 100% true positive, 1 minute MTTR against a 4 minute average."/>
<img src="./assets/proj-siem.svg" width="49%" alt="SIEMSight: a Python SIEM log analysis tool, featured in the HackoSquad Cyber Week 2026 Project Showcase."/>
<img src="./assets/proj-splunk.svg" width="49%" alt="SOC Log Analysis Lab: Splunk, brute-force detection, SYN/FIN scan detection."/>
<img src="./assets/proj-dfir.svg" width="49%" alt="DFIR investigations: Windows event logs, email and endpoint evidence, memory forensics, Zeek log hunting, Linux disk forensics."/>
<img src="./assets/proj-bandit.svg" width="49%" alt="OverTheWire Bandit: all 34 levels completed."/>
<img src="./assets/proj-cp.svg" width="49%" alt="Competitive programming framework: C++ templates, 2,300+ problems solved."/>
</p>

<details>
<summary>Investigation notes and writeups (method and lessons, no flags or credentials)</summary>
<br/>

<!-- TODO: turn each item into a link to its repo or folder once it exists. -->

- Phishing Unfolding: end-to-end SOC investigation
- Credential dumping (T1003) detection and response
- Handbook for the Recently Compromised: Windows event-log intrusion trace
- The Waiting Room: suspicious attachment and workstation evidence analysis
- Day-O: memory forensics and malware process trace
- Strange & Unusual Activity: Zeek log threat hunting
- Dead Endpoint: Linux disk forensics and locked-image recovery
- DNS tunneling and HTTP credential capture with Wireshark and Nmap
- OverTheWire Bandit walkthrough and Splunk brute-force dashboard

</details>

All repositories: **[github.com/engzooz](https://github.com/engzooz?tab=repositories)**

<br/>

<a name="ctfs"></a>
<img src="./assets/h-ctf.svg" width="100%" alt="CTFs and competitions"/>
<img src="./assets/ctf.svg" width="100%" alt="RedReaper Qualification 2026: rank 114 of 369, 1,510 points, 16 flags. Also TryHackMe Downtime, Demon Warrior, H7CTF 2026, Null Origin CTF 2026 and LUN4R CTF 2026 Qualifiers."/>

<br/>

<a name="certifications"></a>
<img src="./assets/h-certs.svg" width="100%" alt="Certifications"/>
<img src="./assets/certs.svg" width="100%" alt="Certifications, newest first: Huawei HCIA-Security V4.0 course, Cisco Cybersecurity Defense Analyst Career Path, Huawei Network Security course, Fortinet NSE 3, Hackviser CORE, Fortinet Threat Landscape 3.0, ARCX CTI 101, Ubuntu Linux Essentials, IBM Cybersecurity Fundamentals, Cisco Introduction to Cybersecurity."/>

<sub>Also: HP LIFE Cybersecurity Awareness, HackerRank Problem Solving (Intermediate) and C# (Basic), AI Literacy (MCIT and Microsoft), Python Basics and HTML/CSS (ITI), CyManabu 2-hour cybersecurity bootcamp.</sub>
<br/>
<sub>Every certificate with its ID and verification link: <a href="./certificate/README.md">certificate/</a></sub>

<br/><br/>

<a name="experience"></a>
<img src="./assets/h-experience.svg" width="100%" alt="Experience and awards"/>

- **TryHackMe, hands-on labs and SOC simulations** (Oct 2025 to present). Top 1% globally, Sapphire league, 45-day best streak, 200+ rooms and 30+ badges. Completion certificates for Advent of Cyber 2022, 2023 and 2024, Hacker Holidays 2026 and the Downtime team event.
- **ICPC MNU Community, head of the scientific committee, mentor and problem setter** (2024 to present). Leading committee activities, mentoring students in algorithms and data structures, and writing contest problems with edge-case test suites.
- **Remote cybersecurity internship programs and bootcamps** (2026). CodeAlpha, 20 Apr to 20 May. Progree, 5 Nov to 5 Dec. CyManabu cybersecurity bootcamp. <!-- TODO: after the completion certificates arrive, add what you actually built or delivered in each. -->
- **Learner Achievement Award**, Cisco Learn-A-Thon 2026.
- **Rank 12**, League of Code, IEEE MUSB at Minia University (Feb 2026).
- **Honorable Mention**, ECPC Qualifications (Aug 2025, team) and ICPC ACPC Kickoff online individual contest (Apr 2025).

<br/>

<img src="./assets/h-roadmap.svg" width="100%" alt="Roadmap"/>

- [x] Cisco and IBM cybersecurity foundations
- [x] Fortinet NSE 3, Huawei Network Security and HCIA-Security courses
- [x] Cisco Cybersecurity Defense Analyst Career Path
- [x] TryHackMe top 1%, Splunk lab, SOC Simulator (90 alerts)
- [x] RedReaper Qualification 2026 (rank 114 of 369) and TryHackMe Downtime
- [ ] Microsoft Sentinel and KQL *(in progress)*
- [ ] Active Directory lab *(in progress)*
- [ ] Sysmon, Sigma rules and detection engineering *(in progress)*
- [ ] **Goal: SOC analyst, then threat hunter**

<br/>

<img src="./assets/h-activity.svg" width="100%" alt="GitHub activity"/>

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/engzooz/engzooz/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/engzooz/engzooz/output/github-contribution-grid-snake.svg" />
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/engzooz/engzooz/output/github-contribution-grid-snake.svg" width="100%"/>
</picture>

<img height="165" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=engzooz&show_icons=true&bg_color=0b1320&border_color=22324a&border_radius=14&icon_color=3ddc97&title_color=5aa9ff&text_color=b4c2d6"/>
<img height="165" alt="Top languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=engzooz&layout=compact&bg_color=0b1320&border_color=22324a&border_radius=14&title_color=5aa9ff&text_color=b4c2d6"/>

<br/><br/>

<a href="https://www.linkedin.com/in/engzooz/"><img src="./assets/btn-linkedin.svg" height="40" alt="LinkedIn"/></a>
<a href="mailto:ziad.ayman.shokry@gmail.com"><img src="./assets/btn-email.svg" height="40" alt="Email"/></a>
<a href="https://tryhackme.com/p/ENGZOOZ"><img src="./assets/btn-tryhackme.svg" height="40" alt="TryHackMe profile"/></a>

<sub><i>"Security isn't about preventing every intrusion. It's about detecting, understanding, and responding faster than the adversary."</i></sub>

</div>
