# Methodology

## Estimand

The primary question is:

> What is the intrinsic net social impact of a marginal, unrestricted $1 million grant, given the organization's plausible marginal uses and current policy agenda?

Positive means benefit; negative means harm. The unit is millions of 2024 USD welfare-equivalent over a **near-to-medium-term, approximately five-year identifiable-impact horizon**. Multi-year consequences of an identified intervention are present-valued, but funds merely retained beyond the horizon receive no value until an eventual use is specified. This is not a lifetime-impact estimand. The philanthropic opportunity cost of not funding another charity is excluded and should be added by a donor making a comparative decision.

## Two-stage model

### Stage 1: What does the marginal dollar buy?

Each organization has uncertain **marginal-use weights** derived from Form 990s, audits, annual reports, fiscal-sponsor disclosures, grant lists, reserve position, and program descriptions. In every draw the weights are normalized to sum to one.

These are not ordinary functional-expense ratios. Average spending may differ from marginal use because:

- restricted funding cannot move freely;
- a large unrestricted gift may accumulate in reserves;
- a new dollar can displace another donor;
- fiscal sponsors combine projects in one return;
- regrantors retain administrative and selection costs; and
- organizations can expand the least constrained activity rather than the average activity.

The source-specific research is in [Marginal-dollar research](MARGINAL_DOLLAR_RESEARCH.md).

### Stage 2: What final outcome does that use cause?

For use *j* in one draw:

```text
impact_j
  = normalized marginal-use share_j
  × funding additionality_j
  × implemented outcome units_j
  × SUM(net-value components per unit_j)
```

The organization total is the sum across uses.

**Funding additionality** covers only (a) how much the marginal grant displaces other funding or activity and (b) the organization's causal share in coalition or field activity. It is deliberately low for advocacy.

**Implemented outcome units per relevant $1 million** incorporate policy adoption, implementation, timing, persistence, and affected scale conditional on fully additional organization activity. They are concrete where possible: additional releases, custody-years averted, serious-crime-equivalent officer-years removed, affected tenant-years, department-years, school-years, households, or medical courses whose access actually changed. This separation avoids discounting adoption or implementation twice.

## Coupled policy packages

All components of one package share the same allocation, additionality, and scale draw. Examples:

- police divestment carries lost crime-control capacity, avoided low-value enforcement, and only actually implemented replacement value together;
- rent regulation carries incumbent stability and supply/misallocation/outsider cost together;
- school-police removal carries avoided exclusion, lost response capacity, and implemented replacement systems together;
- release and sentencing policies carry liberty/family gains and offense/risk-dependent victimization together; and
- medical navigation carries desired treatment benefit and treatment/diagnostic-error harm together.

This prevents crediting an aspiration independently of the policy that is supposed to finance or enable it. Component values are still sampled independently conditional on shared scale; unknown correlations remain a limitation.

## Reserves, administration, and organizational capacity

The model includes explicit zero-valued **unattributed residual** uses for administration, fundraising, fiscal sponsorship, grant selection, and retained runway where public evidence cannot assign them to a final outcome inside the five-year horizon. Zero does **not** mean these functions are useless or that substantive convening has no effect. It means any causal value must be routed into a policy or service package rather than receiving a second capacity-building premium.

Retained funds receive no credit within the estimand unless later spending inside the horizon can be traced. A longer-horizon model should assign them to eventual uses and discount for delay; the reserve sensitivity scenario shows the opposite limiting case in which all such funds eventually follow the currently identified portfolio.

## Default skeptical calibration

The primary inputs are intended to remove charity-favorable assumptions, not to give harms extra moral weight. Benefits and harms must pass the same causal tests: the marginal dollar must fund the relevant activity, the activity must be additional, the organization must deserve only its causal share, and the policy or service must actually be implemented. This is a skeptical calibration rather than a neutral consensus forecast; several empirical and welfare inputs remain contestable judgments. The distinction matters most for low-frequency, high-severity outcomes.

For one effective serious-crime officer-year removed, components include:

- lost deterrence, presence, response, and investigation: −$1.5m / −$450k / −$150k;
- avoided low-value enforcement and coercion: $0 / $50k / $250k; and
- actual timely replacement-service value: −$150k / $0 / $300k.

The staffing calibration reflects Mello's estimate of roughly $310k in victimization-cost reduction per added officer and Chalfin et al.'s estimate of approximately 0.1 homicide averted per officer, while retaining fiscal/enforcement and targeting offsets ([Mello](https://www.princeton.edu/~smello/papers/cops.pdf), [AER: Insights](https://www.aeaweb.org/articles?id=10.1257/aeri.20200792)). It should not be applied mechanically to targeted task transfer that preserves serious-crime capacity; CPE consequently uses department/redesign packages rather than the M4BL/CTPF officer-year package.

For incarceration, pretrial release, housing, schools, prosecution, and youth medicine, the model uses the intervention evidence summarized in [Common evidence](COMMON_EVIDENCE.md) and organization-specific population/design adjustments.

## Distributions and generated outputs

Low/mode/high inputs define triangular distributions. The model uses 250,000 Monte Carlo draws per organization and a fixed seed. Outputs include mean, median, 5th/10th/90th/95th percentiles, conditional probability of net harm, and conditional tail probabilities beyond ±$10m per $1m.

The word **conditional** is essential. These probabilities describe draws inside a subjective model. They exclude the possibility that a pathway is missing, a bound is wrong, the portfolio changed, or the entire causal structure is misspecified.

## Evidence hierarchy

1. Organization-specific randomized or strong quasi-experimental final outcomes.
2. Strong causal evidence for the exact intervention and policy margin.
3. Systematic review or consensus evidence for a close intervention.
4. Audited spending, grant lists, implementation records, and denominators.
5. Organization self-reports and case studies.
6. Judgment and analogy.

No organization here has level-1 evidence from marginal unrestricted funding to final welfare. The numbers are therefore structured priors, not GiveWell-grade CEAs.

## Scott-gift diagnostics

Known gifts are mechanically scaled for orientation. These are not gift-impact estimates because:

- the grant's restrictions and drawdown are usually unknown;
- large grants change reserves and organizational scale;
- advocacy returns are lumpy;
- marginal and average returns differ; and
- many gifts are large relative to annual expense.

Initiate Justice illustrates the problem: its 2024 audit shows a Scott-scale inflow accompanied by a $1.51m annual surplus and major reserve growth, so multiplying a marginal annual-program effect by two would misdescribe the near-term use.

## Remaining weaknesses

1. Advocacy scale and attribution remain unidentified.
2. Marginal-use weights are normalized subjective priors, not audited marginal budgets.
3. Thin-tailed triangular bounds still truncate catastrophic harm and exceptional policy leverage.
4. Value components share policy scale but not richer causal correlations.
5. Heterogeneous case, offense, risk, age, jurisdiction, housing design, school baseline, and medical treatment mix are compressed.
6. Zero-valued reserves may understate later beneficial or harmful deployment.
7. Dollar-equivalent welfare weights are contestable and do not represent moral consensus.
8. Opportunity cost against highly effective global health giving is excluded.

## Reproduction

Every input and source note is in [`models/assumptions.json`](models/assumptions.json). Run [`models/run_models.py`](models/run_models.py) with the Python standard library to regenerate [`models/results.json`](models/results.json).
