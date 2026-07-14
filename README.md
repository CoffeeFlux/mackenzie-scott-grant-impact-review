# MacKenzie Scott grant impact review

**Analysis date:** 2026-07-14
**Scope:** Twelve selected organizations and funds that received MacKenzie Scott gifts.
**Approach:** Independent, EA-style net-impact modeling using public information.

> [!IMPORTANT]
> This is an intentionally selected set of difficult, potentially harm-producing grants—not a representative or portfolio-weighted sample of MacKenzie Scott's giving. The results cannot establish that her overall giving was net harmful or beneficial.

## What this review does and does not establish

The review investigates what a marginal unrestricted grant might fund, which downstream outcomes could follow, and how material benefits and harms compare under declared assumptions. It is designed to expose neglected harm pathways and sign-reversal assumptions.

It does **not** provide measured organization-level causal effects, objective probabilities, a retrospective accounting of Scott's actual gifts, or an estimate of her full giving portfolio. The numerical results are auditable back-of-the-envelope calculations (BOTECs), not GiveWell-grade cost-effectiveness analyses.

## Bottom line

Financial and program research indicates that these organizations are predominantly advocacy organizations or regranting intermediaries. In most cases the donor dollar buys staff, organizing, communications, general-support grants, convening, and runway—not the downstream public service invoked by the campaign.

The model ties every hoped-for offset to the same policy-success and implementation draw as its associated harm. It makes reserve and administrative use explicit and gives no separate final-outcome credit to organizational capacity itself within the approximately five-year identifiable-impact horizon.

Under the **default skeptical calibration**:

- **M4BL and CTPF are strongly negative inside the model.** Both primarily scale divestment/transformation advocacy; disclosed “community safety” activity is not a separately delivered offset.
- **Critical Resistance and Right to the City lean negative.** Police/prison abolition and strict rent-regulation tails respectively drive the results.
- **Fair and Just Prosecution leans negative.** Narrow misdemeanor and integrity work is outweighed by the modeled broad-discretion tail.
- **CJE/NBFN and Spark are indeterminate to negative.** Unrestricted or network funding is unlikely to buy predominantly low-risk direct bail.
- **CPE and CJSF are very close to zero but slightly negative.** Their approaches are more targeted than broad abolition, but final-outcome evidence is absent and replacements count only when implemented.
- **NHLP leans positive; Initiate Justice is near zero/slightly positive.**
- **CSE is indeterminate with a wide downside tail.** Its cash and navigation are modeled through actual changed medical access, without a separate generic family-benefit credit.

These remain auditable BOTECs, not organization-specific causal estimates. Probabilities are conditional on declared subjective priors and should never be read as objective odds.

## Report index

| Organization/fund | Assessment | Report |
|---|---|---|
| Critical Resistance | Lean harmful; abolition and prison-capacity tails | [Report](reports/01_critical_resistance.md) |
| Movement for Black Lives | Negative under base assumptions | [Report](reports/02_m4bl.md) |
| Community Justice Exchange / NBFN | Indeterminate to lean harmful | [Report](reports/03_cje_nbfn.md) |
| Right to the City Alliance | Lean harmful | [Report](reports/04_right_to_the_city.md) |
| Communities Transforming Policing Fund | Negative under base assumptions | [Report](reports/05_ctpf.md) |
| Spark Justice Fund | Indeterminate to lean harmful | [Report](reports/06_spark_justice.md) |
| Center for Policing Equity | Near zero / slightly harmful; very uncertain | [Report](reports/07_center_policing_equity.md) |
| Communities for Just Schools Fund | Near zero / slightly harmful | [Report](reports/08_cjsf.md) |
| Fair and Just Prosecution | Lean harmful | [Report](reports/09_fair_and_just_prosecution.md) |
| National Housing Law Project | Lean positive, uncertain | [Report](reports/10_nhlp.md) |
| Initiate Justice | Near zero / slight positive | [Report](reports/11_initiate_justice.md) |
| Campaign for Southern Equality | Indeterminate; wide medical downside | [Report](reports/12_campaign_southern_equality.md) |

## Supporting files

- [Methodology](METHODOLOGY.md)
- [Cross-organization comparison](COMPARISON.md)
- [Marginal-dollar financial and program research](MARGINAL_DOLLAR_RESEARCH.md)
- [Sensitivity and model drivers](SENSITIVITY.md)
- [Parameter provenance and interpretation](PARAMETER_NOTES.md)
- [Common intervention evidence](COMMON_EVIDENCE.md)
- [Machine-readable assumptions](models/assumptions.json)
- [Reproducible model](models/run_models.py)
- [Generated results](models/results.json)

## Interpretation

Figures are **millions of 2024 USD welfare-equivalent per marginal unrestricted $1 million** over an approximately five-year identifiable-impact horizon. Identified multi-year effects are present-valued; unspecified later use of retained funds is outside the base estimand. Positive is benefit; negative is harm. “10th–90th percentile” is an interval from the input priors, not a confidence interval.

The Scott-gift tables are mechanical linear diagnostics only. Large unrestricted gifts change reserves, scale, and future budgets nonlinearly, and public records rarely trace them to a specific program or outcome.

## Appropriate uses

Use these reports to identify harm mechanisms, expose sign-reversal assumptions, and rerun explicit priors. Do not use them as measured causal effects, objective probabilities, or a direct ranking against GiveWell top charities without adding philanthropic opportunity cost.

## Reproduce the results

The models require Python 3 and use only the standard library. From the repository root, run:

```bash
python3 models/run_models.py
python3 models/run_sensitivity.py
```

These commands regenerate `models/results.json` and `models/sensitivity_results.json` using fixed seeds. Re-running the model demonstrates computational reproducibility; it does not validate the assumptions.

## Provenance and review status

The research, drafting, and modeling were produced with substantial assistance from OpenAI's Codex under iterative human direction and review. The analysis relies on public filings, organization publications, and cited external research. It has not been peer-reviewed, and no reviewed organization has verified the allocation or causal assumptions.

Corrections are welcome. Please open a GitHub issue identifying the report, disputed claim or parameter, and the best available public source.

## License

Research text and data are available under [CC BY 4.0](LICENSE.md); model code is available under the [MIT License](LICENSE.md).
