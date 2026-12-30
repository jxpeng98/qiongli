# Evaluate a candidate dataset

## Method

### Step 1: Translate the Design into Data Requirements

Before searching for datasets, specify exactly what data the study needs:

| Requirement | Question to Answer | Example |
|------------|-------------------|---------|
| **Unit of observation** | What entity is one row? | Individual employee / firm-quarter / country-year |
| **Population** | Who/what is included? | Full-time employees in tech firms, 2018–2023 |
| **Time coverage** | What period do you need? | Pre/post intervention; rolling 5-year window |
| **Geographic scope** | Where? | US only / OECD / global |
| **Key variables** | What must be measurable? | Remote work status, productivity, team composition |
| **Treatment identification** | How is treatment/exposure identified? | Policy change date, random assignment, eligibility threshold |
| **Frequency** | How granular? | Monthly, quarterly, annual, one-time cross-section |
| **Sample size requirement** | Minimum viable N? | Power analysis → N ≥ 500 for MDE = 0.2 SD |

### Step 2: Search for Candidate Datasets

#### Where to Search

| Source Category | Examples | Typical Access |
|----------------|---------|---------------|
| **Government/census** | Census Bureau, BLS, Eurostat, OECD.Stat, World Bank Open Data | Open/free; may require registration |
| **Academic repositories** | ICPSR, Harvard Dataverse, UK Data Service, Zenodo | Free for academic use; DUA may required |
| **Panel/survey data** | PSID, NLSY, SOEP, SHARE, HILDA, CFPS | Application + DUA; 2–12 week lead time |
| **Administrative data** | Tax records, hospital records, education systems | Restricted; IRB + data agreement; months of lead time |
| **Commercial/proprietary** | Compustat, CRSP, Refinitiv, LinkedIn, patent databases | Institutional subscription required |
| **Web/API data** | Twitter/X API, GitHub API, OpenStreetMap | Rate limits; terms of service; ethical review |
| **Primary collection** | Surveys (Prolific, MTurk, Qualtrics), interviews, experiments | Full control but costly and time-consuming |

#### How to Evaluate

For each candidate dataset, assess:

| Criterion | What to Check | Rating |
|-----------|--------------|--------|
| **Coverage** | Does it include the target population and time period? | Full / Partial / None |
| **Granularity** | Is the unit of observation fine enough? | Exact match / Needs aggregation / Too coarse |
| **Key variables** | Are treatment, outcome, and control variables available? | All / Most / Missing critical |
| **Identification** | Can you identify the treatment/exposure timing? | Strong / Weak / Not possible |
| **Sample size** | Sufficient for your power requirement? | Sufficient / Marginal / Too small |
| **Quality** | Measurement reliability, response rates, known issues? | High / Moderate / Low |
| **Access** | Time to obtain, cost, restrictions? | Immediate / Weeks / Months |
| **License** | Can results be published? Can data be shared? | Open / Academic only / Restricted |
| **Documentation** | Codebook, data dictionary, technical reports available? | Comprehensive / Basic / Poor |
| **Recency** | Latest available year/wave? | Current / 2–3 years lag / Stale |

### Step 3: Build the Comparison Matrix

```markdown
## Candidate Dataset Comparison

| Criterion | Dataset A | Dataset B | Dataset C (Primary) |
|-----------|-----------|-----------|---------------------|
| **Name** | PSID | Census ACS | Prolific Survey |
| **Coverage** | US households, 1968– | US population, 2005– | Custom sample |
| **Unit** | Individual-year | Person or household | Individual |
| **Key variables** | ✅ Income, employment | ⚠️ No WFH variable pre-2019 | ✅ Custom measures |
| **Treatment ID** | ⚠️ No policy variation | ⚠️ Cross-sectional only | ✅ Randomized |
| **N** | ~9,000 families | ~3.5M per year | 500 (custom) |
| **Access** | DUA, 4 weeks | Open | Immediate |
| **Cost** | Free | Free | $3/participant |
| **Documentation** | Excellent | Excellent | Self-generated |
| **Limitation** | Panel attrition | No longitudinal link | External validity |
```

### Step 4: Assess Data Combination Feasibility

When a single dataset is insufficient:

| Combination Strategy | When to Use | Key Challenges |
|---------------------|------------|----------------|
| **Merge on identifier** | Same entities appear in both datasets | Key matching, privacy, coverage mismatch |
| **Contextual enrichment** | Add area-level statistics to individual data | Ecological fallacy; aggregation level mismatch |
| **Imputation from external** | Missing variable can be imputed from related dataset | Imputation validity; measurement error |
| **Triangulation** | Different datasets address different parts of the RQ | Integration logic must be pre-specified |

### Step 5: Make a Recommendation

| Component | What to Document |
|-----------|-----------------|
| **Primary dataset** | Name, access route, expected timeline |
| **Backup option** | If primary access fails |
| **Combination strategy** | If multiple sources needed |
| **Main risks** | Coverage gaps, access delays, measurement limitations |
| **Mitigation** | What you'll do if risks materialize |

### Step 6: Document Access and Ethics

| Item | What to Record |
|------|---------------|
| **Access procedure** | DUA, application, subscription, IRB requirement |
| **Timeline** | Expected time from application to data receipt |
| **Cost** | Subscription, collection costs, incentive payments |
| **Data storage** | Where data will be held; encryption; retention period |
| **Sharing restrictions** | Can cleaned data be shared? Conditions? |
| **Citation requirement** | Required citation or acknowledgment for the dataset |
| **Terms of use** | Any restrictions on methodology, publication, or derivative data |

### Formal outputs

- `DatasetPlan`: write `RESEARCH/[topic]/design/dataset_plan.md`.
