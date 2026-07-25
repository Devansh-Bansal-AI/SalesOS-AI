# SalesOS AI — Enterprise Support Policy & SLA

This document outlines the technical support and Service Level Agreement (SLA) provided to Professional and Enterprise tier customers.

## 1. Support Channels
- **Ticketing Portal:** Accessible 24/7 via the customer success portal.
- **Email Support:** support@salesos.ai
- **Phone Support:** Available for Enterprise customers via dedicated hotline.

## 2. Severity Levels & Response Times
| Severity | Description | Initial Response (Business Hours) | Initial Response (24/7 Enterprise) | Target Resolution |
| :--- | :--- | :--- | :--- | :--- |
| **Sev 1 (Critical)** | Core platform is down. No SDRs can log in or access AI agents. | 1 Hour | 15 Minutes | 4 Hours |
| **Sev 2 (High)** | Major feature degraded (e.g., Copilot side-panel failing to load context). | 4 Hours | 2 Hours | 24 Hours |
| **Sev 3 (Normal)** | Minor bugs, aesthetic issues, or non-critical feature malfunctions. | 1 Business Day | 1 Business Day | Next Release |
| **Sev 4 (Low)** | Feature requests, general questions, billing inquiries. | 2 Business Days | 2 Business Days | As Applicable |

## 3. Service Level Agreement (Uptime Guarantee)
SalesOS AI guarantees a monthly uptime of **99.9%** for hosted Professional and Enterprise customers. 
Uptime is calculated as: `(Total Minutes in Month - Downtime Minutes) / Total Minutes in Month`.

**Service Credits for SLA Breach:**
- 99.0% - 99.89%: 10% credit of monthly fee
- 95.0% - 98.99%: 25% credit of monthly fee
- < 95.0%: 50% credit of monthly fee

## 4. Maintenance Windows
Standard scheduled maintenance occurs on Sundays between 2:00 AM and 4:00 AM EST. Customers will be notified 72 hours in advance of any maintenance expected to cause downtime.

## 5. Exclusions
Downtime caused by third-party LLM providers (e.g., Google Gemini or OpenAI API outages) is excluded from the SLA calculation unless a failover is configured and available.
