# HarvestIQ – Onion Storage & Price Analysis
## Design Document – Release 1.0

**Client:** Girna Valley Farmer Producer Company Ltd., Nashik  
**Project:** HarvestIQ – Procurement and Price Analytics  
**Document Version:** 1.0 – Approved  
**Date:** 15 December 2026  
**Document Status:** Approved

---

## 1. Project Overview

The HarvestIQ project aims to analyse onion procurement, sales, market prices, member payments and storage performance for Girna Valley Farmer Producer Company Ltd.

The main objectives are:

- Compare the prices paid to farmers with the Lasalgaon APMC market prices.
- Analyse purchase and sale prices by month, variety and grade.
- Identify payments made after the allowed seven-day period.
- Calculate storage quantity loss and storage costs.
- Analyse whether storing Rabi onions generates better returns than selling at harvest.
- Provide a dashboard and findings report to support board-level decisions.

### Technology Stack

- Python 3.11 or later – Data processing.
- DuckDB – Data querying and database management.
- Parquet – Storage of processed data.
- Polars or pandas – Data manipulation.
- Pandera or Great Expectations – Data validation.
- Streamlit – Interactive dashboard.
- Docker – Reproducible environment.
- GitHub Actions – Automated testing.

---

## 2. Data Sources

### 2.1 Client Transaction Data

The client provided twelve monthly CSV files covering December 2025 to November 2026.

The files contain 3,747 transaction rows in total.

The transaction data includes the following fields:

- TXN_NO
- TXN_DATE
- TYPE
- PARTY_CODE
- PARTY_NAME
- MOBILE
- VILLAGE
- VARIETY
- GRADE
- QTY
- UNIT
- RATE
- AMOUNT
- MARKET
- PAY_DATE
- REMARKS
- CHAWL_NO

Raw files will be preserved without manual modification.

### 2.2 Public Market Data

Daily wholesale prices and arrivals for onion will be collected from Agmarknet.

Required markets:

- Lasalgaon APMC
- Pimpalgaon Baswant APMC

Required market information:

- Minimum price
- Maximum price
- Modal price
- Daily arrivals

Required period: 1 December 2025 to the latest available date within the project period.

The public market data guide identifies Agmarknet as the main source, with CEDA Agri Market Data and data.gov.in as additional sources for filling or checking gaps.

The source, download date, market-name mapping and missing dates will be documented.

Public market data will never be manually edited.

### 2.3 Report Formats

The project will consider the two existing client report formats:

1. Monthly Board Summary.
2. Members Paid Late report.

The dashboard and findings report will support the information required in these formats.

---

## 3. Data Flow

The proposed data flow is:

### Input Data

- Twelve monthly client transaction CSV files.
- Daily Agmarknet market prices and arrivals.
- Client report formats and business rules.

### Data Cleaning and Processing

- Load the original transaction files without changing them.
- Standardize column names and data types.
- Normalize transaction types and date formats.
- Standardize onion variety and grade categories using documented mappings.
- Convert all quantities into quintals.
- Convert rates into rupees per quintal.
- Identify duplicates, test records and invalid records.
- Validate missing values and inconsistent amounts.
- Record every correction and every excluded row with a reason.
- Assign every source row a status: loaded, corrected, or set aside, with a reason wherever applicable.

### Output

- Clean transaction data.
- Daily public market price data.
- Member, village, centre, market and calendar tables.
- Storage and sales analysis datasets.
- Dashboard measures and findings report.

---

## 4. Database Design

The proposed logical tables are based on BRD section 7.3.

### 4.1 Transactions Table

Purpose: Store cleaned purchase and sales transaction records.

Proposed information:

- Transaction number
- Transaction date
- Transaction type
- Party code
- Village
- Variety
- Grade
- Quantity in quintals
- Rate per quintal
- Amount
- Market identifier, where applicable
- Centre identifier, where available
- Payment date
- Chawl number

### 4.2 Members Table

Purpose: Maintain member identification using codes only.

Farmer names and mobile numbers must not appear in processed outputs.

### 4.3 Villages Table

Purpose: Store the village information associated with member transactions.

### 4.4 Centres Table

Purpose: Maintain the collection centre information.

### 4.5 Markets Table

Purpose: Maintain the market names and their corresponding Agmarknet market identifiers.

### 4.6 Calendar Table

Purpose: Support date-based analysis, monthly summaries and weekly market arrival analysis.

### 4.7 Daily Public Prices Table

Purpose: Store daily onion market prices and arrivals.

Proposed information:

- Market
- Date
- Commodity
- Variety, where available
- Minimum price
- Maximum price
- Modal price
- Arrivals
- Source information

Final table columns and relationships will be confirmed during implementation after validating the actual data.

### 4.8 Proposed Table Relationships

- Transactions will link to Members using Party Code.
- Transactions will link to Villages and Centres using their respective identifiers, where available.
- Transactions will link to Markets where market information is available.
- Daily Public Prices will link to Markets using the market identifier and date.
- Calendar will support date-based analysis across transactions and public market prices.

Final keys and relationships will be confirmed after data validation.

---

## 5. Business Rules and Measures

### 5.1 Quantity Standardization

All quantities will be converted into quintals.

- 1 quintal = 100 kg.
- 1 bag or gonya = 50 kg unless the remark specifies otherwise.

### 5.2 Rate Standardization

Rates below ₹100 are treated as rates per kg and multiplied by 100 to convert them into rates per quintal.

### 5.3 Grade-Based Market Comparison

The comparison rules are:

- Grade A – Lasalgaon maximum price.
- Grade B – Lasalgaon modal price.
- Grade C – Lasalgaon minimum price.

Comparison will use the same purchase date and the applicable grade rule.

### 5.4 Average Price Paid

Calculate the average price paid to members per quintal by:

- Day
- Month
- Variety
- Grade
The average price will be calculated as total purchase amount divided by total quantity in quintals.

### 5.5 Price Difference

Compare the member purchase price against the applicable Lasalgaon market benchmark.

Show the difference in:

- Rupees per quintal.
- Percentage.

The percentage calculation and sign convention will be documented consistently in the implementation.

Price Difference = Member Purchase Price − Market Benchmark Price

Price Difference % = (Price Difference / Market Benchmark Price) × 100

### 5.6 Sale Price Comparison

Compare the company's sale price with the modal price of the market where the sale took place, on the sale date.

### 5.7 Gross Margin

Calculate gross margin per quintal:

Gross Margin = Sale Value per Quintal − Purchase Value per Quintal.

Results will be summarized by month.

### 5.8 Payment Delay

The agreed payment rule is seven calendar days from the purchase date.

A payment made within seven calendar days is considered on time.

The final payment date for instalment payments is a proposed assumption from the team Decision Log and requires confirmation.

Calculate:

- Days from purchase to payment.
- Share of payments made within seven days.
- Late payments by centre and month.

### 5.9 Storage Loss

For Rabi onions stored in chawls:

- Monthly quantity loss = 4%.
- Loss is calculated on the remaining quantity.

Example:

Initial quantity = 1,000 kg.

After one month = 960 kg.

After two months = 921.6 kg.

This rule will be applied until the storage in-charge's notebook is checked.

### 5.10 Storage Cost

Storage cost = ₹35 per quintal per month.

This is the business rule stated in BRD section 11, pending verification against the storage in-charge's notebook.

### 5.11 Storage Return

Analyse the return from storing Rabi onions by considering:

- Sale value of stored onions.
- Value they would have fetched at harvest using the Lasalgaon modal price in the purchase month.
- Quantity lost during storage.
- Storage costs.

The results will be shown by chawl and month wherever the available records support the analysis.

---

## 6. Data Validation and Quality Checks

The following checks will be implemented.

### 6.1 File-Level Checks

- Confirm all twelve monthly files are available.
- Check expected columns.
- Check file readability.
- Record the number of rows received from each file.

### 6.2 Transaction Checks

- Validate transaction numbers.
- Validate transaction dates.
- Validate purchase and sale transaction types.
- Identify exact duplicate rows.
- Identify test and demonstration records.
- Check missing values.
- Check invalid quantities and rates.
- Check whether transaction dates fall within the expected project period.

### 6.3 Quantity and Amount Checks

- Verify quantity units.
- Convert quantities into quintals.
- Convert rates into rupees per quintal.
- Compare transaction amounts with quantity multiplied by rate.
- Where the file and bank disagree, use quantity × rate as correct and list the affected row, as stated in the BRD.

### 6.4 Payment Checks

- Identify missing payment dates.
- Identify payment dates before purchase dates.
- Calculate payment delays.
- Identify payments exceeding seven calendar days.

### 6.5 Market Data Checks

- Validate market names.
- Check minimum, modal and maximum price values.
- Verify that minimum price is not above modal price and modal price is not above maximum price.
- Check positive prices.
- Record missing market dates.
- Record source and download information.
- Check for missing or invalid arrival values.

### 6.6 Row Accountability

Every received transaction row must be accounted for as:

1. Loaded.
2. Loaded with a documented correction.
3. Set aside with a documented reason.

The monthly row counts must reconcile with the original files.

Failed mandatory checks will stop the processing run with a clear error message.

---

## 7. Data Privacy and Security

The transaction files contain personal information.

The following rules will be followed:

- Farmer names and mobile numbers will not appear in processed outputs.
- Farmers will be identified using codes only.
- Raw client transaction files will remain outside version control.
- Personal information will not appear in dashboards, reports, logs or screenshots.
- Only required and approved data will be used in the final deliverables.
- Access to raw transaction files will be restricted to authorized team members only.

---

## 8. Dashboard Design

A Streamlit dashboard will be developed for the board and project users.

### 8.1 Main Dashboard Sections

1. Procurement and purchase price analysis.
2. Purchase price versus market price comparison.
3. Sales price and gross margin analysis.
4. Member payment delays.
5. Storage quantity loss and storage return.
6. Market arrivals and price trends.

### 8.2 Dashboard Filters

- Month
- Farmer Code
- Centre
- Grade

### 8.3 Existing Report Support

The dashboard will support:

- Monthly Board Summary.
- Members Paid Late report.

### 8.4 Performance Expectations

- Dashboard should open in under five seconds on an ordinary laptop.
- Dashboard should work on a phone screen.
- Findings should be traceable to the underlying data tables.
- Personal farmer information, such as names and mobile numbers, must not be displayed.

Marathi dashboard labels remain an open client point.

---

## 9. Findings Report and Data Quality Note

### 9.1 Findings Report

The findings report will be limited to six pages.

It will summarize:

- Purchase price compared with market price.
- Sales price and gross margins.
- Payment delays.
- Storage performance.
- Important findings by month, variety and grade.

Every reported number must be traceable to a data table.

### 9.2 Data Quality Note

The data quality note will document:

- Missing values.
- Duplicate records.
- Test records.
- Invalid dates.
- Quantity and rate corrections.
- Excluded rows and reasons.
- Missing market data days.
- Public data sources and download dates.
- Number of rows affected by each issue.
- Recommendations based on the analysis findings.

---

## 10. Open Questions and Pending Confirmations

The following points require clarification or verification.

1. Whether Lasalgaon is the comparison market for all village or the nearest APMC should be used.
2. How sales marked Direct (export) should be compared.
3. Whether bags are always 50 kg.
4. How stored onion should be traced when the chawl number is blank.
5. Whether rows without member codes can be matched to members.
6. Whether Marathi labels are required on the dashboard.
7. Whether the final payment date should be used for instalment-based payments.
8. Confirmation of storage loss and storage cost using the storage in-charge's notebook.
9. Confirmation of the proposed Batch ID/Date and Farmer Code method for linking purchases to sales.

Open questions will be tracked in the project Decision Log.

---

## 11. Reproducibility and Development Workflow

The project will follow a reproducible workflow.

- Raw input files will be preserved unchanged.
- Data cleaning and corrections will be implemented through code.
- SQL transformations will be documented.
- Validation tests will run during processing.
- Automated tests will run on every pull request.
- A single command will rebuild the project outputs.
- The pipeline should produce the same results when run twice on a clean machine.
- Raw transaction files containing personal information will not be committed to the Git repository.

All project changes will be submitted through reviewed pull requests in the common team repository.

Each team member will commit their own work using their own GitHub account.

---

## 12. Acceptance Criteria

The project will be checked against the BRD acceptance requirements.

1. Monthly row counts reconcile with loaded and set-aside records.
2. Every purchase is matched with a Lasalgaon price for its day or listed as unmatched with a reason.
3. A selected member's purchase comparison matches a manual calculation.
4. Payment-within-seven-days results match a manual check for one month.
5. Storage return for one chawl and month can be explained line by line.
6. The pipeline produces repeatable results.
7. No farmer name or phone number appears outside the raw files.
8. The client's walkthrough is completed successfully.
9. The dashboard supports all agreed filters: Month, Farmer Code, Centre and Grade.

---

## 13. Approval Status

**Document:** HarvestIQ Design Document – Release 1.0

**Current Status:** Approved

**Submitted for Client Approval:** Completed

**Approval Date:** 15 December 2026

Development beyond the first data slice will remain paused until client approval or written permission is received.

---

## 14. Reference Documents

1. GirnaFPC-BRD-v1.0 – Business Requirements Document, issued 14 December 2026.
2. PUBLIC_MARKET_DATA_GUIDE – HarvestIQ Release 1.0.
3. GirnaFPC_report_formats – Monthly Board Summary and Members Paid Late report formats.
4. GVFPC_transactions_Dec25_Nov26 – Twelve monthly transaction CSV files.
5. Onion Storage & Price Analysis – Team Decision Log, dated 14 December 2026.

---

## 15. Work Division

| Area | Owner | Support |
|---|---|---|
| Loading | Papai Mondal | Ramalaxmi Putti |
| Validation | Manisri | Gayatri |
| Market Data | Gayatri | Papai Mondal |
| Dashboard | Ramalaxmi Putti | Manisri |
| SPOC / Report | Ramalaxmi Putti | All Members |