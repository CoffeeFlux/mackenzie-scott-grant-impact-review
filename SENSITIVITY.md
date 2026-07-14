# Sensitivity and model drivers

The model's intervals describe uncertainty **inside** the declared bounds. Allocation error, omitted pathways, wrong causal structure, fat tails, and moral-weight disagreement remain outside them.

## Mean contribution by principal use

| Organization | Main adverse use | Mean contribution | Other modeled uses, net | Total mean |
|---|---|---:|---:|---:|
| Critical Resistance | Prison campaigns −0.84; police abolition −0.53 | −1.37 | +0.11 | −1.26 |
| M4BL | Police divest/reinvest package | −1.49 | −0.21 | −1.70 |
| CJE / NBFN | Network/abolition campaigns | −0.56 | +0.04 | −0.52 |
| Right to the City | Rent/tenant-power regulation package | −2.70 | +0.22 | −2.48 |
| CTPF | Police-transformation regrants | −2.41 | +0.02 | −2.39 |
| Spark | Decarceration/jail-closure regrants | −0.75 | +0.03 | −0.71 |
| CPE | Department/data and redesign packages | −0.05 | approximately 0 | −0.05 |
| CJSF | School-safety/discipline bundle | −0.06 | approximately 0 | −0.06 |
| FJP | Broad discretion policy influence | −0.60 | +0.09 | −0.51 |
| NHLP | Rent regulation | −0.17 | +0.43 | +0.26 |
| Initiate Justice | Resentencing/decarceration | −0.04 | +0.08 | +0.04 |
| CSE | TYEP changed medical access | −0.86 | +0.07 | −0.78 |

Zero-valued administration/reserve shares are included in total allocation but omitted from “other modeled uses.”

## Police calibration

For M4BL, CTPF, and CR, one effective serious-crime officer-year removed has three components:

| Component | Low / mode / high |
|---|---|
| Lost deterrence, response, investigation, and presence | −$1.5m / −$450k / −$150k |
| Avoided low-value enforcement/coercion | $0 / +$50k / +$250k |
| Net timely replacement-service value | −$150k / $0 / +$300k |

The component means sum to approximately −$550,000 per effective officer-year. This is not applied to every nominal police-dollar reduction: the unit is **effective serious-crime capacity actually lost**, after task targeting. CPE instead uses department/redesign engagements because its observed work often reallocates calls while retaining violence response.

M4BL and CTPF remain negative unless the joint package's net value is approximately zero or positive. This is because their disclosed positive-sounding alternatives are mainly downstream policy aspirations, not separately delivered services. CR also remains negative with its police component set to zero under the current prison-abandonment prior.

## Direct-bail versus abolition-network scenarios

CJE/NBFN's sign depends more on grant restriction than on the average pretrial study:

- Unrestricted CJE support is modeled as roughly 68% network/abolition campaigning and 11% direct bail in average normalized draws.
- A grant explicitly restricted to a screened low-risk bail pool should use a different model, plausibly 60–85% direct release.
- NBFN's published principles oppose risk assessment, electronic monitoring, house arrest, and forced program compliance, and its member funds have heterogeneous offense eligibility. That weakens extrapolation from marginal low-level defendants.

Spark has a similar but better-disclosed regrant mix: recent named grants are principally decarceration, jail-closure, and budget organizing, with only a minority plainly buying direct bail or services.

## Housing sign reversals

- RTTC's rent-regulation package contributes −$2.70m mean versus +$0.22m from other modeled uses. Its negative contribution would need to fall by roughly 92% to reach break-even, holding everything else fixed. The sign is therefore mostly a claim about whether strict regulation affects many tenant-years and generalizes the documented supply/misallocation mechanism.
- NHLP's rent-regulation channel contributes −$0.17m against +$0.43m from legal, eviction, voucher, preservation, fair-housing, and homeowner work. Rent harm would need to be roughly 2.5 times larger to flip the mean. NHLP's sign is more robust because its observed portfolio is materially different from RTTC's.

## CSE treatment uncertainty

TYEP's cash and navigation are one pathway:

```text
program allocation
× completed visit and changed-access probability
× additional treatment/continuity courses
× [desired treatment benefit + treatment/diagnostic-error harm + inseparable logistics value]
```

The per-course component means are approximately +$46,700, −$56,700, and +$2,000, so the net mean is only about −$8,000 per attributable course. Scale turns that small per-course sign into a wide organization result. Treatment mix, ages, continuation versus initiation, and long-run outcomes could readily reverse the central sign; the large interval is more informative than the median.

## Near-zero portfolios

CPE and CJSF have medians of only −$0.04m and −$0.03m per $1m. Their conditional harm probabilities should not be summarized as strong evidence of harm: small sign-crossing program effects sit alongside explicit zero-valued operating shares. Exact implementation evidence matters more than the simulated percentage.

Initiate Justice is also near zero. Its improved financial evidence shows why: about 46% of normalized marginal-use draws go to reserve/admin, and direct grants/stipends were negligible in 2024. A future spending model could move the sign once those reserves are deployed.

## Executed structural sensitivities

[`models/run_sensitivity.py`](models/run_sensitivity.py) reruns every organization with 100,000 fixed-seed draws per scenario. It uses common random numbers, so changes are caused by the parameter transformation rather than simulation noise. Full medians, intervals, and sign probabilities are in [`models/sensitivity_results.json`](models/sensitivity_results.json).

The base column here is the 100,000-draw sensitivity baseline and therefore differs slightly from the 250,000-draw headline run.

### Advocacy scale and unidentified retained funds

“Half advocacy scale” halves `units_per_relevant_m` for uses tagged as advocacy, policy, network, regranted, department/redesign, knowledge, or intermediate activity. It tests lower realized leverage, not lower welfare value per implemented unit. “Deploy residual” sets every non-attributed reserve/admin weight to zero and renormalizes the identified uses, an intentionally extreme assumption that all otherwise-unidentified money follows the known portfolio inside the horizon.

| Organization | Base mean | Half advocacy scale | Deploy residual now |
|---|---:|---:|---:|
| Critical Resistance | −$1.26M | −$0.57M | −$1.52M |
| M4BL | −$1.71M | −$0.85M | −$2.45M |
| CJE / NBFN | −$0.52M | −$0.24M | −$0.65M |
| Right to the City | −$2.48M | −$1.24M | −$3.02M |
| CTPF | −$2.38M | −$1.19M | −$2.97M |
| Spark | −$0.71M | −$0.36M | −$0.86M |
| CPE | −$0.05M | −$0.03M | −$0.07M |
| CJSF | −$0.06M | −$0.03M | −$0.08M |
| FJP | −$0.50M | −$0.25M | −$0.63M |
| NHLP | +$0.25M | +$0.13M | +$0.31M |
| Initiate Justice | +$0.04M | +$0.02M | +$0.08M |
| Campaign for Southern Equality | −$0.79M | −$0.83M | −$0.94M |

Halving advocacy leverage moves most organizations toward zero but does not reverse a headline mean. CSE moves slightly downward because the transformation halves its positive mixed legal/advocacy pathway but not direct medical access. Immediate deployment of unattributed residuals makes negative portfolios more negative and positive portfolios more positive. This demonstrates why reserves cannot simply receive a generic benefit: their sign depends on the eventual use.

### Police crime-response calibration

This scenario changes only the `crime_response_loss` component shared by CR's police campaign, M4BL, and CTPF. It leaves avoided enforcement and implemented-substitute values unchanged.

| Organization | Half loss: mean / P(harm) | Base: mean / P(harm) | Double loss: mean / P(harm) |
|---|---:|---:|---:|
| Critical Resistance | −$0.92M / 73% | −$1.26M / 82% | −$1.94M / 89% |
| M4BL | −$0.76M / 87% | −$1.71M / 96% | −$3.60M / 99% |
| CTPF | −$0.85M / 84% | −$2.38M / 98% | −$5.44M / >99% |

All three remain negative when the modeled crime-response loss is halved. That is meaningful robustness within this structure, but it does not validate the advocacy-success or serious-crime-capacity units. If campaigns reliably remove only low-value tasks while preserving serious-crime capacity, those units themselves should approach zero; CPE is modeled on a separate, targeted department/redesign basis for that reason.

### CSE medical value

| Treatment-harm assumption | Mean | Median | 10th–90th percentile | P(harm) |
|---|---:|---:|---:|---:|
| Half base harm | +$2.27M | +$1.58M | −$1.68M to +$7.24M | 26% |
| Base | −$0.79M | −$0.43M | −$6.95M to +$4.84M | 55% |
| Double base harm | −$6.91M | −$4.63M | −$19.22M to +$1.96M | 80% |

This is a genuine sign reversal. CSE's headline should remain indeterminate because its result is dominated by unsettled treatment-benefit and treatment-harm valuation rather than a stable organization-level effect.
