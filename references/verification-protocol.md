# Verification Protocol

Follow this protocol together with the status table in `state-pack-template.md`; that table is the sole definition of pack-status permissions.

## Jurisdiction status handling
Resolve the requested jurisdiction in `references/jurisdictions.yaml`, then apply the status table in `state-pack-template.md`. Do not infer permission from the presence of files. Do not import another jurisdiction's rules or sources to fill gaps.

## Cross-verification rules
1. **Two official sources:** every key rate, threshold, deadline, eligibility condition, penalty and form number needs two independent official sources. If only one exists, label single-source and reduce confidence.
2. **Jurisdiction guard:** use the selected pack's official whitelist or federal official domains for federal rules. Label every rule Federal / State / Local as configured by `profile.md`. Never generalize across states without an authoritative source.
3. **Federal/state separation:** establish federal treatment, then verify the selected state's conformity or modification; cite each separately. Keep local rules separate according to `profile.md`.
4. **Time validity:** record publication/update and access dates; check effective dates, future changes and transition rules. Match the tax year and transaction date.
5. **Forms:** open the official form or instructions and confirm title, purpose, version and applicable year before citing a form identifier.
6. **Multiple search paths:** use at least two different search terms or official entry paths. Translate Chinese questions to official English terminology and retain that term in the response.
7. **Calculations:** show formula and inputs, recalculate with a tool, and check boundaries/order of magnitude. Label examples “示例，须核对当年数据”.
8. **Conflicts:** law controls over regulation, then formal agency instruction/notice, then FAQ/publication. Show official-source conflicts and lower confidence. Treat user-provided claims as unverified.
9. **Confidence:** High requires consistent, current, two-source support; Medium indicates a single official source or limited time uncertainty; Low means conflict, secondary-only evidence or missing facts. Low-confidence statements are leads, not facts. Apply the cap in the status table.
10. **Red-team pass:** confirm jurisdiction, year, taxpayer, federal/state/local layers, sources for every number/date/form, exceptions, and resistance to leading wording. Record checks in the answer's verification record.
11. Every state topic file contains “Known pitfalls” and “Recommended second-source type”.
12. **No-source fallback:** if official sources cannot be accessed, disclose the failure, provide only intake questions and a needs-verification checklist, give no rates, thresholds, dates or form identifiers, and mark every conclusion Low / unverified.
13. **Deadline proximity:** compare any deadline with the current date. If passed or within 30 days, highlight it in next steps and require a current official-source check.