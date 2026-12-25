# Reviewer notes

Thesis (recorded before analysis, from Alex's pick 2026-12-24): DOTI's 311 ledger splits by what is being asked and who is assigned it, and closure times will differ more by case type and department than by neighborhood or council district.

Claims most likely to be challenged:
- The 42.0 vs 2.0 day department medians. They rest on ClosedDate minus CreatedDate as recorded. If ClosedDate is an administrative closure rather than work completion, especially for design cases, the gap measures processing, not work duration. The brief states this alternative in "What this might mean" and asks DOTI to publish what ClosedDate records.
- The Lowry Field neighborhood median (23.2 days). It is a case-mix result: 251 of its closed cases are Transportation Design cases at a 124.7-day median. The brief prints that mix alongside the neighborhood figure and implies no neighborhood-level cause.
- The use of Issue_Name__C as the case-type field. Case_Type__c is blank on all 29,956 records; Issue_Name__C is populated on all records. The substitution is labeled in the brief, sources, and verification.

Methods checks that could not be completed:
- Pavement-condition and traffic-calming joins named in the pick: not computed. No join between this case ledger and those layers is made, so no joined finding is claimed; stated in sources.md.
- Exposure: the layer carries no road-mileage, traffic, or population denominator at case level, so no request rate per unit of exposure is computed; stated prominently in the brief.
- Work-completion date: the dataset records no date separate from ClosedDate, so administrative closure vs physical completion cannot be separated; stated in the brief.

Surprising finding: the dataset's own Case_Type__c field is blank on every one of its 29,956 records, and the two main intake channels (PocketGov and Phone) record identical closed-case medians (3.77 days) while departments differ by a factor of 21.
