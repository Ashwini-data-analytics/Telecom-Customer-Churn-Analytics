# Power BI Documentation
## Telecom Customer Churn Analytics

### 1. Project Overview

Power BI was used to develop an interactive customer churn analytics report using the cleaned IBM Telco Customer Churn dataset.

The dashboard helps explore customer churn patterns, contract performance, service subscriptions, billing behaviour and customer-level details.

### 2. Data Source

- Dataset: IBM Telco Customer Churn
- Source: Kaggle
- Original records: 7,043
- Original columns: 21
- Data source file: `telecom_customer_churn_cleaned.csv`

### 3. Tools and Features

- Power BI Desktop
- Power Query Editor
- DAX
- Data Modelling
- Calculated Columns
- Measures
- Interactive Visualizations
- Bookmarks
- Slicers
- Drill-through
- Report Page Tooltips
- Performance Analyzer

### 4. Report Pages

#### Page 1 – Executive Overview

**Purpose:** Provide a high-level overview of customer churn and contract performance.

Visuals:
- KPI Cards
- Treemap
- Ribbon Chart
- Line and Clustered Column Chart
- Matrix
- Gauge

#### Page 2 – Customer Behaviour

**Purpose:** Explore customer tenure, billing, demographic patterns and churn associations.

Visuals:
- Multi-row Card
- Scatter Chart
- Funnel
- Key Influencers
- Decomposition Tree
- Matrix

#### Page 3 – Services & Billing

**Purpose:** Analyze service subscriptions, customer billing and churn-related patterns.

Visuals:
- Waterfall Chart
- Matrix
- Treemap
- Scatter Chart
- Table
- Smart Narrative

#### Page 4 – Customer Details

**Purpose:** Explore customer-level information, including tenure, contract, subscribed services, charges and churn status.

Features:
- Customer-level table
- Interactive filtering
- Customer drill-through

#### Supporting Page – Churn Tooltip

**Purpose:** Display additional churn-related information when users hover over supported report visuals.

### 5. DAX Measures

The report includes the following measures:

- Total Customers
- Churned Customers
- Retained Customers
- Churn Rate
- Retention Rate
- Average Tenure
- Average Monthly Charges
- Average Total Charges
- Churned Average Tenure
- Retained Average Tenure
- Total Monthly Charges
- Churned Monthly Charges
- Retained Monthly Charges
- Average Churned Monthly Charges
- Customer Count
- Churn Target
- Churn Gap

### 6. Calculated Columns

- Customer Status
- Tenure Group
- Tenure Sort
- Monthly Charge Group
- Customer Type

### 7. Interactive Features

- Interactive slicers
- Slicer synchronization across report pages
- Page navigation buttons
- Reset Filters bookmark
- Collapsible slicer panel using bookmarks
- Report page tooltip
- Customer drill-through
- Visual interactions
- Conditional formatting

### 8. Key Business Findings

- Overall customer churn rate: 26.54%.
- Month-to-month contract churn rate: 42.71%.
- Fiber optic service churn rate: 41.89%.
- Electronic check payment churn rate: 45.29%.
- Senior citizen churn rate: 41.68%.
- Short-tenure customers show a higher churn association.

### 9. Data Limitations

- The dataset contains customer-level snapshot information.
- No network or call-level performance data is available.
- No historical monthly revenue timeline is available.
- `TotalCharges` represents cumulative historical charges.
- Analysis identifies associations, not causation.
- Churned customers' monthly charges are not confirmed future revenue loss.

### 10. Final Deliverable

`Telecom_Customer_Churn_Dashboard.pbix`

### 11. Conclusion

Power BI was used to build an interactive customer analytics report combining customer KPIs, segmentation, service analysis, billing analysis and customer-level exploration. The dashboard presents business findings through interactive visualizations and supports data-driven customer retention analysis.