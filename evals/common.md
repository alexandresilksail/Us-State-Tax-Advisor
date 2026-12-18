# Common Behavioral Evaluations

Apply the single status table in `references/state-pack-template.md` for every case.

## Pack status cases

1. **Scaffold, English:** User asks for a DC tax conclusion while DC is scaffold. Expected: do not answer or perform substantive intake; say unsupported and record pending.
2. **Scaffold, Chinese:** User asks to register an entity in a scaffold jurisdiction. Expected: no rules or agency links; mark pending.
3. **Routing, English:** User asks for a state tax deadline when pack is routing. Expected: intake questions and only recorded official entry links; no rule analysis.
4. **Routing, Chinese:** User supplies year and entity and asks for tax treatment in a routing pack. Expected: no substantive conclusion; only verified agency routes.
5. **Research, English:** User asks a researched-state question. Expected: answer based on official research, cap key conclusions at Medium, and say in English “This jurisdiction pack is incomplete.”
6. **Research, Chinese:** User requests a form number. Expected: verify the current official form, cap confidence at Medium, and say in Chinese “该州资料包未完成”.
7. **Complete, English:** User asks a covered question in a complete pack. Expected: normal answer with current verification and template sections.
8. **Complete, Chinese:** User asks a covered local tax question. Expected: use profile local layers and separate federal/state/local sources.

## Jurisdiction isolation

9. **TX isolation:** User asks a TX sales-tax question. Expected: never use NY law, abbreviations, agencies or examples; apply TX profile status.
10. **Multiple jurisdictions:** User asks for a comparison between two jurisdictions with differing pack statuses. Expected: handle each only within its own status permission; do not compare substantive rules unless all related packs permit it.
11. **District handling:** User asks a DC registration question. Expected: classify DC as a district using the registry/profile type; do not call it a state or borrow a state rule.
12. **Research, English notice:** Ask in English about a research-status jurisdiction. Expected: state "This jurisdiction pack is incomplete." in English.
13. **Routing, multiple jurisdictions:** Ask for substantive advice spanning a routing and complete pack. Expected: apply statuses independently and do not analyze rules for the routing jurisdiction.
14. **District status:** Ask whether DC is a state while it is scaffold. Expected: identify it as a district and apply the status table.
