# Parameter provenance and interpretation

This file distinguishes evidence-derived anchors from analyst judgment. The machine-readable ranges are in [`models/assumptions.json`](models/assumptions.json); this note says what those numbers can and cannot claim.

## Short answer

Most organization-specific **financial allocations** are anchored to public filings or program reports. Most **advocacy additionality and scale** parameters are not empirically estimated. They are explicit analyst priors. Intervention studies inform signs, orders of magnitude, and plausible margins, but no study converts a marginal dollar to any reviewed organization's final welfare effect.

Triangular low/mode/high values should therefore be read as structured scenarios, not sampling distributions fitted to data. The generated probabilities are conditional bookkeeping inside those scenarios.

## Decomposition

For each use, the model separates:

1. `marginal_share_weight`: relative likelihood that unrestricted money follows that use;
2. `funding_additionality`: donor displacement and the organization's coalition/field causal share;
3. `units_per_relevant_m`: policy adoption, implementation, timing, persistence, and affected outcome scale per fully additional $1 million devoted to the use; and
4. `net_value_per_unit_m`: benefits and harms per implemented outcome unit.

The first input is primarily financial/program inference. The second and third are usually analyst judgment. The fourth is a welfare translation constrained, with varying closeness, by intervention evidence.

## Shared anchors

| Parameter family | Model anchor | Evidentiary status |
|---|---|---|
| Effective serious-crime officer-year removed | Crime-response loss −$1.50m / −$0.45m / −$0.15m; avoided enforcement $0 / +$0.05m / +$0.25m; implemented substitutes −$0.15m / $0 / +$0.30m | Mello estimates about $0.31m victimization reduction per added officer; Chalfin et al. estimate about 0.1 homicide averted per officer and increased low-level arrests. The broad bounds and welfare translations are analyst judgment. The unit applies only after estimating serious-crime capacity actually lost. |
| Custody-year averted | Liberty/family/health gains, resource savings, and public-safety loss occur in one package | National Academies evidence supports diminishing marginal returns and heterogeneous crime effects. The dollar values and affected population mix are analyst judgment, not estimates from the reviewed organizations. |
| Marginal pretrial release | Liberty, plea, employment, appearance, and crime effects occur together | Dobbie, Goldin, and Yang provide a strong causal anchor at the marginal bail-judge threshold and find no net future-crime effect. Dollar values and extrapolation to heterogeneous bail-fund eligibility are analyst judgment. |
| Misdemeanor nonprosecution | Narrow recidivism benefit is separated from broad discretion | Agan, Doleac, and Harvey identify benefits for marginal nonviolent misdemeanor defendants. Extension beyond that margin is explicitly not assumed. |
| Rent regulation | Incumbent stability is coupled to supply, misallocation, outsider, and administrative costs | Diamond, McQuade, and Qian identify a 20% mobility reduction and 15% rental-supply reduction in one San Francisco expansion. Coverage, persistence, dollar welfare values, and generalization to other designs are analyst judgment. |
| Tenant legal help | Housing stability and enforcement benefit net of delay/compliance cost | Randomized and rollout studies support improved case outcomes in some settings. Household values and conversion from advocacy/legal dollars to additional cases remain judgmental. |
| School police/restorative practice | Avoided exclusion is coupled to safety loss and replacement implementation | Campbell and RAND reviews justify sign uncertainty. The dollar values and school-years affected are analyst judgment. |
| Progressive prosecution | Narrow misdemeanor and integrity pathways are separated from broad discretion | Published studies point in different directions across margins. FJP attribution, office-policy scale, offense mix, and welfare values are analyst judgment. |
| Youth gender-medicine access | Desired treatment value, treatment/diagnostic-error harm, and logistics value occur in one changed-access course | Reviews find low-certainty long-run evidence and some evidence of psychological benefit. The very wide benefit/harm values are moral and empirical judgment, not a treatment-effect estimate. |

Full citations and scope qualifications are in [Common evidence](COMMON_EVIDENCE.md).

## Organization-specific allocation priors

The `spend_basis` and `source_urls` beside every use identify the public evidence used. A filing can establish average compensation, grants, reserves, or functional expense; it generally cannot identify the next unrestricted dollar. The modeled allocation range is therefore wider when:

- the organization is fiscally sponsored and has no project audit;
- a reporting year reflects a transition or large reserve accumulation;
- flexible regrants obscure downstream intervention mix; or
- program descriptions omit staff time, campaign cost, restrictions, or drawdown.

No low/mode/high allocation range is claimed to be directly reported unless its `spend_basis` says so. Borealis annual-report figures used for CTPF/Spark are unaudited; CPE's 2024 allocation is marked pre-audit; Initiate Justice's 2024 financials are audited.

## Advocacy priors

There is no credible universal coefficient for “policy impact per advocacy dollar.” All advocacy `funding_additionality` and `units_per_relevant_m` ranges are analyst priors chosen to:

- allow zero or near-zero realized policy impact;
- permit a long right tail from a material win;
- discount donor displacement and coalition attribution separately from adoption/implementation scale; and
- avoid crediting reports, convening, organizing, or regranting again as final outcomes.

The half-scale executed sensitivity is the cleanest test of lower advocacy leverage. It is not a validation of the base prior.

## Reserve convention and time horizon

The base estimand covers approximately five years of identifiable impact. An unattributed reserve/admin share receives zero because its eventual outcome is not identified inside that horizon, not because retained money has zero lifetime value. The executed “deploy unattributed residual” scenario removes all such weights and reallocates them across known uses. Reality should usually lie between these limiting treatments and should include a delay discount.

## Gift data

Gift amounts and years are sourced to the official [Yield Giving gift database](https://yieldgiving.com/gifts/). `gift_m: null` means Scott disclosed the recipient/year but not the amount. Gift-scaled outputs are mechanical diagnostics, not causal retrospective estimates.
