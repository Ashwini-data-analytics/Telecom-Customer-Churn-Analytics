# Telecom Customer Churn Analytics
## Business Decisions, Recommendations & Implementation Strategy

### 1. Project Overview

**Project:** Telecom Customer Churn Analytics  
**Dataset:** IBM Telco Customer Churn  
**Records Analyzed:** 7,043 customers  
**Churned Customers:** 1,869  
**Retained Customers:** 5,174  

**Objective:** Identify customer segments with higher churn rates, understand customer behaviour and translate analytical findings into practical customer-retention decisions.

---

### 2. Key Analytical Findings

| Business Metric | Analytical Finding |
|---|---:|
| Overall Churn Rate | 26.54% |
| Customer Retention Rate | 73.46% |
| Month-to-Month Contract Churn | 42.71% |
| One-Year Contract Churn | 11.27% |
| Two-Year Contract Churn | 2.83% |
| 0–12 Months Tenure Churn | 47.44% |
| Fiber Optic Customer Churn | 41.89% |
| Electronic Check Payment Churn | 45.29% |
| Customers Without Tech Support Churn | 41.64% |

**Customer Behaviour Comparison**

| Average Metric | Churned Customers | Retained Customers |
|---|---:|---:|
| Tenure | 17.98 months | 37.57 months |
| Monthly Charges | 74.44 | 61.27 |
| Total Charges | 1,531.80 | 2,549.91 |

These findings describe observed patterns in the dataset. They do not independently establish the causes of customer churn.

---

### 3. Key Business Decisions

#### Decision 1: Prioritize Month-to-Month Customers

**Finding:** Month-to-month customers have a 42.71% churn rate.

**Business Decision:** Prioritize this segment for customer-retention initiatives and evaluate suitable incentives for longer-term contracts.

#### Decision 2: Strengthen Early-Tenure Retention

**Finding:** Customers with 0–12 months of tenure have a 47.44% churn rate.

**Business Decision:** Introduce a structured first-year customer-retention program and monitor customer experience during the initial months.

#### Decision 3: Investigate Fiber Optic Customer Experience

**Finding:** Fiber optic customers have a 41.89% churn rate.

**Business Decision:** Investigate service quality, pricing, complaints and customer-support experience before making service or pricing changes.

#### Decision 4: Review Electronic Check Payment Experience

**Finding:** Electronic check users have a 45.29% churn rate.

**Business Decision:** Examine the payment journey for possible friction and evaluate alternative payment options.

---

### 4. Actionable Business Recommendations

| Priority | Recommendation | Proposed Business Action |
|---|---|---|
| High | Early Customer Retention | Introduce onboarding and 30/60/90-day customer follow-ups. |
| High | Contract Strategy | Test suitable incentives for annual and two-year contracts. |
| High | Fiber Optic Experience | Investigate service quality, pricing, complaints and support issues. |
| Medium | Payment Experience | Review electronic-check friction and communicate available payment options. |
| Medium | Customer Support | Review support needs among customers without Tech Support. |
| Medium | Churn Monitoring | Monitor churn rates across contract, tenure, service and payment segments. |

**Expected Business Benefits**

- Improved customer-retention processes.
- Earlier identification of customers who may be at risk of leaving.
- Better understanding of service and payment-related issues.
- More informed contract and customer-support decisions.
- Continuous monitoring of customer-retention performance.

These are expected benefits, not measured results of this analytical project.

---

### 5. Implementation Roadmap

**Phase 1 – Identify**

Segment customers by contract type, tenure, internet service and payment method.

**Phase 2 – Investigate**

Review customer complaints, pricing, service quality and payment experience to understand potential churn drivers.

**Phase 3 – Pilot**

Test targeted retention campaigns and customer-support improvements with selected customer segments.

**Phase 4 – Measure**

Track churn rate, retention rate, campaign response and customer satisfaction.

**Phase 5 – Optimize**

Compare pilot results and expand only those strategies that demonstrate measurable improvement.

---

### 6. Final Business Conclusion

The analysis of 7,043 telecom customer records identified an overall churn rate of 26.54%.

The strongest observed churn patterns were found among month-to-month contract customers (42.71%) and customers in their first 12 months of tenure (47.44%). Fiber optic customers (41.89%) and electronic check users (45.29%) also showed higher churn rates within their respective categories.

The comparison between churned and retained customers showed that churned customers had lower average tenure (17.98 months versus 37.57 months) and lower average total charges (1,531.80 versus 2,549.91), but higher average monthly charges (74.44 versus 61.27).

**Final Business Recommendation:**

The business should prioritize early-tenure and month-to-month customers for retention initiatives, investigate fiber optic service experience and review the electronic-check payment journey.

A structured approach combining customer segmentation, targeted retention pilots and continuous performance monitoring can support more informed customer-retention decisions.

---

### 7. Project Limitations

- The dataset represents a customer-level snapshot.
- Detailed call logs, network outages, customer complaints and historical service-usage records were not available.
- The analysis identifies associations and patterns, not confirmed causes of churn.
- Actual future revenue loss and the financial impact of retention initiatives were not calculated.

### 8. Future Scope

- Integrate customer complaint and service-interaction data.
- Improve customer-level churn monitoring.
- Extend customer lifetime value analysis.
- Evaluate retention campaigns through measurable business outcomes.
- Track service and payment experience over time.

---

**Document Purpose:** This document serves as the central business-decision reference for the Telecom Customer Churn Analytics project. Its findings, decisions, recommendations and conclusion should remain consistent with the project presentation, README and interview discussion.