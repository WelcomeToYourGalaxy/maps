# Round 81 — outside reserve managers, and the three open owner decisions

Worked 9 December 2026, same day as rounds 79 and 80. The owner delegated the three open decisions
("use your best guess") and asked for the managers row only, as many places as possible.

```
                          start of 9 Dec      end of round 80     end of round 81
Outside reserve managers  100 of 144 = 69%    105 of 144 = 73%    111 of 144 = 77%
Gold custodians            61 of 108 = 56%     61 of 108 = 56%     63 of 109 = 58%
Swap lines                 95 of 192 = 49%     97 of 192 = 51%     97 of 192 = 51%
```

## Managers: +6 places, target of 76% met

Named ties (merge_links, `managers.json`):
- **IRQ** — RAMP. CBI media office, 3 September 2019 (cbi.iq/news/view/1259, read directly):
  a banking relationship with RAMP including investment in World Bank bonds, under a plan for
  cooperation on reserve management and dollar bonds of not less than 300 million dollars.
- **UZB** — RAMP. CBU press release, 18 September 2026 (read directly): cooperation under RAMP
  since 2020, extension for three years under discussion.
- **UKR** — World Bank Treasury. PRIME, 22 January 2018, quoting NBU deputy governor Churiy: up to
  one billion dollars of reserves handed to the World Bank to manage. Interfax-Ukraine carried the
  same statement. No source names RAMP.

Undisclosed state (`gaps.json['managers_external_undisclosed']`):
- **SGP** — MAS Sustainability Report 2021/22: five externally managed mandates, US$1.8 billion,
  Green Investment Programme, funded from the Official Foreign Reserves. Reverses round 69's blank.
- **NGA** — CBN Annual Report 2009 s.2.3.3 (five additional Asset Managers approved; allocation
  framework) and 2011 statements note 22 (reserve on fund managers' investments). Both read from
  the PDFs directly.
- **ARE** — upgraded from trade press to the CBUAE's own reserve-management page (External Fund
  Management Policy; mandates awarded to asset managers). Page refuses curl; read via fetch and a
  search index.

Confirmed blank: **POL** (Central Banking interview: equity exposure built internally, futures then
ETFs). Leads not converted, with reasons, are in `FINISH_THREE_ROWS.md` section 6.

## Decisions taken

1. Zambia counted as a gold holder on its own accounts (`gold_holders_own_accounts`).
2. Peru filed on `gold_abroad_undisclosed` (bars abroad on term deposit, no bank named).
3. `dup_parties.py` stoplist: 'white', 'house'.

## Script changes

- `coverage.py`: GOLDP includes `gold_holders_own_accounts`; the "custodian but no holding" count
  now excludes places counted that way.
- `mk_have.py`: GOLD_HOLDERS kept in step.
- `dup_parties.py`: two GENERIC words.
