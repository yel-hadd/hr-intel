# Review sources and theme codebook

## Indeed (default): `memo23/apify-indeed-reviews-ppr`

Input (company names work; one run can cover several companies):
```json
{"companies": ["HubSpot", "Salesforce"], "companySections": ["reviews"], "maxReviewsPerCompany": 100, "maxItems": 200,
 "enrichEmails": false}
```
Optional: `"reviewCountry": "US"` (two-letter code) and `"reviewJobTitle": "Account Executive"` to segment.

Fields:
```
url,overallRating,submissionDate,currentEmployee,jobTitle,location,title.text,pros.text,cons.text,text.text,workAndLifeBalanceRating.rating,compensationAndBenefitsRating.rating,jobSecurityAndAdvancementRating.rating,managementRating.rating,cultureAndValuesRating.rating
```
`url` identifies the company. `submissionDate` is text ("November 4, 2026").

## Glassdoor (option): `memo23/apify-glassdoor-reviews-scraper`

Input (one start URL per company; newest first):
```json
{"startUrls": [{"url": "https://www.glassdoor.com/Reviews/HubSpot-Reviews-E227605.htm"}], "command": "reviews",
 "maxItems": 100, "sortReviewsBy": "DATE", "includeEmployerReviewAggregates": true,
 "reviewInsights": false, "painPointAnalysis": false, "enrichEmails": false}
```
Fields:
```
recordType,name,allReviewsCount,ratings,employer.shortName,reviewDateTime,ratingOverall,summary,pros,cons,advice,jobTitle.text,location.name,isCurrentJob,lengthOfEmployment,ratingWorkLifeBalance,ratingCompensationAndBenefits,ratingCareerOpportunities,ratingCultureAndValues,ratingSeniorLeadership,ratingRecommendToFriend,ratingCeo,ratingBusinessOutlook,hasEmployerResponse
```
One record per company has `recordType: "employerReviewAggregates"`. It carries the all-time count (`allReviewsCount`) and average ratings (`ratings`), so use it for the headline rating and the individual reviews for themes and trends.

## Theme codebook

Tag each review's pros and cons with every theme that applies. A theme counts once per review per side.

| Theme | Includes |
|---|---|
| Pay & benefits | salary, bonus, equity, raises, benefits, PTO |
| Manager | direct manager quality, support, micromanagement, 1:1s |
| Leadership & strategy | executives, direction, reorganizations, communication from the top |
| Growth | promotions, career paths, learning, mobility |
| Workload & balance | hours, burnout, on-call, targets, pace |
| Culture & people | colleagues, values, collaboration, politics |
| Job security | layoffs, restructuring, stability |
| Inclusion & belonging | fairness, diversity, respect, psychological safety |
| Onboarding & enablement | training, ramp time, tools, documentation |
| Work model | remote, hybrid, office mandates, flexibility |
| Targets & quotas | sales or ops quotas, territory, attainability (role-specific) |

Net score per theme = % mentioning it as a pro − % mentioning it as a con. A theme in 15% or more of cons is a top issue.
