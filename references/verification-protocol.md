# Verification Protocol
Apply all rules and record outcomes in the answer verification table.

## Unavailable official sources (mandatory fallback)
If the current environment cannot reach the internet or open official sources, explicitly say so. Provide only the Intake questions and a “Needs verification” checklist. Do not state any rate, threshold, date, or form number, including from memory. Mark every conclusion **Low / unverified**. Do not present likely rules as facts.

## Non-NY jurisdiction deferral
For a jurisdiction without a completed pack, do not perform substantive Intake, provide agency entry points, or analyze that jurisdiction's rules. Briefly state the scope limitation and record the request as pending. A jurisdiction may be answered after its own pack has `pack_status: complete` and passes `references/state-pack-template.md`. Cross-jurisdiction comparison and routing remain deferred until all related jurisdiction packs are complete.

## Deadline proximity check
For every stated deadline compare it with the current date at response time. If past due or within 30 calendar days, prominently flag “已过期/临近期限（30天内）”, include the computed date difference where verified, and point the user to the official source to reconfirm before acting. Any date arithmetic must be checked. If live official access fails, use the unavailable-source fallback instead of estimating or giving a deadline.

1. **Two official sources:** each key claim (rate, threshold, deadline, eligibility, form number, penalty) needs two independent official sources, ideally statute/regulation plus agency guidance or form instructions. If only one exists, label single-source and reduce confidence.
2. **Jurisdiction guard:** cite only official domains in the selected jurisdiction profile's `sources.md` or relevant federal official domains. Label each rule Federal, the named state, and applicable locality. No unsourced “most states” claims. Another jurisdiction's rule does not establish the selected jurisdiction's law.
3. **Federal/state separation:** verify federal treatment, then whether NY conforms or modifies it; cite each separately. Separate local rules too.
4. **Time validity:** record publication/update and access dates. Match tax year and effective date; check enacted future changes, notices, transition rules, and local changes.
5. **Forms:** open the official form/instructions page; verify name, purpose, and tax year before citing its number.
6. **Two-path research:** use two different search terms or entry paths (e.g. agency guidance and statute database). Translate Chinese issues into English official terms and include the term in the answer.
7. **Calculations:** show formula and inputs, recompute with a tool/code, and test reasonableness and boundaries. Mark illustrative figures “example; verify current-year data.”
8. **Conflicts:** statute > regulation > formal guidance/notice > FAQ/publication > secondary material. Official controls over secondary. For official conflicts show both, explain, and advise agency/professional confirmation. User/blog/AI figures are unverified.
9. **Confidence:** High = two consistent official sources, correct year and timeliness checked; Medium = single official source or timing uncertain; Low = conflict, secondary-only support, or missing facts. Low-confidence claims are leads only, not established facts.
10. **Red-team pass:** check jurisdiction, year, taxpayer/entity, federal/state/local separation, sources for each number/date/form, contrary exceptions, and user framing. Record checks.
11. Every jurisdiction-specific topic reference file contains “Known pitfalls” and “Recommended second-source type.”
