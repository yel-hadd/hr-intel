# Compliance notes

HR Intel helps people make hiring decisions. It does not make them. This page is practical guidance as of December 2026, **not legal advice**. Laws differ by country and change often, so check with counsel before you rely on any output for a decision about a person.

## What each skill touches

| Skill | Personal data? | Main risks |
|---|---|---|
| benchmarking-salaries | No (job postings) | Posted ranges are not actual pay; don't present them as market truth |
| tracking-competitor-hiring | No (job postings, company data) | Recruiter names may appear in LinkedIn job data; don't store or use them |
| analyzing-employer-reviews | Pseudonymous review text | Never try to identify reviewers; quote briefly |
| writing-job-descriptions | No | Pay-transparency and anti-discrimination rules for the posting itself |
| sourcing-candidates | **Yes** (names, profiles, optional work emails) | GDPR and similar laws, LinkedIn's terms, automated decision rules |

## Sourcing candidates

**LinkedIn's terms.** LinkedIn's User Agreement forbids scraping. In *hiQ Labs v. LinkedIn* (9th Cir. 2022 and the 2022 district court ruling), scraping public profiles was found not to violate the US Computer Fraud and Abuse Act, but hiQ was still held to have breached the User Agreement, and the case ended in a $500,000 judgment against hiQ. Proxycurl, a profile-data API, shut down in July 2025 after LinkedIn sued. HR Intel uses Actors that read public profiles without logging in to any LinkedIn account. The contract risk still exists: keep volumes proportionate to real open roles, and use LinkedIn Recruiter or your ATS for large-scale work.

**GDPR and UK GDPR** (candidates in the EU/UK, wherever you are):
- *Lawful basis:* legitimate interest in recruiting for a specific role. Do a short legitimate-interest assessment and keep it.
- *Minimisation (Art. 5):* collect only job-relevant data. The skill never requests photos, pronouns, phone numbers or personal emails.
- *Transparency (Art. 14):* tell candidates within one month of collecting their data, or at first contact if sooner. The outreach drafts include a notice line; link it to your privacy notice.
- *Retention:* the skill writes a delete-by date into every shortlist file. Delete on time, and immediately on request.
- *Automated decisions (Art. 22):* fit notes are decision support. A person reviews every profile and decides who to contact.

**EU AI Act.** AI systems used to recruit or select people (placing targeted job ads, analysing and filtering applications, evaluating candidates) are high-risk under Annex III. Obligations for these systems were deferred to 2 December 2027. If you build HR Intel into a recruiting process in the EU, plan for the deployer duties: human oversight, logging, informing candidates. Emotion recognition in the workplace has been banned since February 2025; HR Intel does none.

**United States:**
- *New York City Local Law 144:* automated employment decision tools that substantially assist hiring decisions for NYC jobs need an annual independent bias audit and notice to candidates. Ranking candidates with this toolkit and relying on that ranking could count. Check with counsel.
- *Illinois HB 3773* (in force January 2026): employers may not use AI in ways that discriminate in recruitment or hiring, and must give notice when AI is used.
- *Colorado AI Act:* its high-risk AI duties have been delayed and changed (2026 law SB 26-189) and are on hold as of December 2026. Watch for changes.
- *State privacy laws* (California CCPA/CPRA and others) apply to applicant data, including notice at collection.

**Fairness.** The skills tell the model never to infer or mention protected characteristics or their proxies, and not to penalise career gaps. That reduces risk but cannot guarantee unbiased results: you are responsible for how you use the shortlist.

## Employer reviews

Review text is written under pseudonyms, but details can identify a person. The skill paraphrases or quotes fewer than 20 words and never speculates about authorship. Don't use the analysis to find, contact or act against reviewers.

## Job descriptions and pay transparency

Many jurisdictions require a pay range in job postings (see the list in the writing-job-descriptions skill's reference). The EU Pay Transparency Directive (2023/970) had to be transposed by 7 June 2026; check your member state's law.

## Data you keep

Everything HR Intel saves stays in your working folder (`hr-intel-data/`, `hr-intel-reports/`, `hr-intel.config.md`). The repository's `.gitignore` excludes these. Don't commit candidate data to a repository.
