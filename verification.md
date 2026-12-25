# Verification

## Pre-flight audit
Audit script: code/audit.py (output: data/audit_output.txt, generated during build, before charts and prose).
- Zero/null sentinel handling: Case_Type__c is null on all 29,956 rows and is not used; it is excluded from every denominator and the brief uses Issue_Name__C (0 nulls, 22 values) instead, labeled as such. ClosedDate is null on 1,563 rows; those rows are excluded from every close-time denominator and the count is printed wherever medians are used. No negative close times exist (0), and no zero-length sentinel dates were found: CreatedDate spans 2023-12-21 to 2026-12-20, ClosedDate 2023-12-22 to 2026-12-19.
- Matched-vs-excluded sample for sentinel-based filters: the close-time population is the 28,393 rows with a ClosedDate; the excluded 1,563 rows are the not-yet-closed / no-closed-date set (largest statuses among all rows with no ClosedDate are the Routed and Re-Routed statuses recorded in the audit output). Excluded rows are "no closed date recorded," not zero days, and no median treats them as a duration. Neighborhood: recorded 28,620, excluded (null) 1,336; council: recorded 28,610, excluded (null) 1,346; excluded rows are "not recorded," not a place.
- Numerator/denominator unit agreement: every share is cases / cases (rows / rows); every close-time figure is days between two dates on the same case record. No rate mixes units.
- Counter of all unique values for every column used in a categorical grouping or filter: recorded in full in data/audit_output.txt (Case_Type__c 0 unique + null on all rows, STATUS 35, ASSIGNED_AGENCY__C 8, Assigned_Department__c 22, PRIORITY 3, ORIGIN 9, Issue_Name__C 22, neighborhood and council counters in stats.json).

## Join hygiene
- No external join was performed. Neighborhood and council district are fields carried in the source layer itself: match rates are the field recording rates, 28,620 of 29,956 (95.5 percent, derived) for neighborhood and 28,610 of 29,956 (95.5 percent, derived) for council district; unmatched shares are printed in the brief and the unmatched records may differ systematically (they are concentrated among cases with no ClosedDate), which is why no rate is computed on the recorded subset alone without the count being shown.
- Intersection cross-street snapping: not applicable; no spatial join is used.
- Physical scale: 29,956 case records citywide are reported as case counts, not as street segments, miles, or locations treated as unique sites; a single street can carry many cases.
- Internal control group: intake channel. Closed-case medians for PocketGov (16,055 closed) and Phone (11,826 closed) are both 3.77 days (derived), recorded in stats.json control_origin. Intake channel therefore does not show the difference that department and issue show; the control is descriptive and does not rule out case-mix differences within channels.

## Sync gate
README dependency list matches the code's actual imports: requests (code/pull_data.py); pandas (audit, build_stats); matplotlib (charts); Pillow (hero_composite). Every number in brief-draft.md was cross-checked against stats.json during QA (totals, closed share, issue counts and medians, department counts, medians and the 21.4 ratio, neighborhood and council counts and medians, Lowry Field department split recomputed from the raw pull, status share, intake control, human-scale pothole share).

## Methods checklist
- Base rates/exposure: counts and close times are within-ledger; the layer carries no road-mileage, traffic, or population exposure denominator at case level, stated prominently in the brief; no rate per unit of exposure is computed and no causal pattern is implied.
- Direction of causality: considered for department, issue, and neighborhood differences; case mix differs across groupings, no causal claim is made, and the administrative-closure alternative is stated in "What this might mean."
- Category/definition changes: no change in issue names or status values over 2023-12-21 to 2026-12-20 is documented in the layer; values are reported as recorded, and the sparse 2023 tail (143 cases) is flagged with no year comparison made.
- Exact date range: CreatedDate 2023-12-21 to 2026-12-20 as recorded, stated in the brief. No policy-effect window is claimed, so no policy-in-effect check applies.
- Join match rate: no join; field recording rates are 95.5 percent (derived) for both neighborhood and council district, printed in the brief.
- Small counts: counts printed with percentages; groups under 30 flagged in stats.json (for example Loading Zone 11 cases, ADA Business Signs 20).
- Official definitions: issue, status, department, and district values are the city's as recorded in the layer. No external plan or standard is compared, so no plan definition is cited.

## Story gate
Thesis: see reviewer-notes.md (recorded before analysis, from Alex's 2026-12-24 pick).
Cold-reader evidence (fresh reader, brief only, 2026-12-25): point returned in one sentence - "Denver's DOTI 311 cases close at two speeds: maintenance asks like potholes in about 2 days, design asks like new signs and markings in about 6 to 10 weeks, and the department median gap is 42 days against 2" - matches the recorded thesis in substance. Most memorable number: 42 vs 2 days, which is the headline finding. Where it got bored/lost: the council-district finding reads as a null result after the department finding; noted - retained because the pick asked for district differences and a narrow range is the verified answer, and the lede/finding order is unchanged.
Human-scale conversions (derived, recomputed from stats.json): potholes are about 1 in 3 cases in the ledger (10,836 of 29,956); the Transportation Design median of 42.0 days is about 6 weeks.
