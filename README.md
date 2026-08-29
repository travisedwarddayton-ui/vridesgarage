# vridesgarage

Client research project — **V-Rides Customs and Exotics LLC** ("V Rides Garage", vridesgarage.com),
a Miami classic-car / restomod dealer-builder.

## Deliverable
- **`V-Rides-Garage_BI-Dossier_2026-06-17.pdf`** — 6-page business-intelligence dossier
  (business model, legal entity, revenue model, customers, marketing, competitive landscape).

## research/
- `vridesgarage_dossier.md` — dossier source (markdown)
- `vridesgarage_dossier.html` — styled HTML (intermediate)
- `*.html` — raw fetch captures (homepage, contact, sunbiz, bizapedia — all returned
  Cloudflare/CAPTCHA walls; kept as evidence of access attempts)

## Key constraint
The company's own site **and** every corporate registry (Sunbiz, Bizapedia, OpenCorporates,
BisProfiles, Buzzfile) are Cloudflare/CAPTCHA-protected — automated retrieval blocked. The dossier
is built from third-party open sources with explicit confidence labels and no fabricated figures.

## Top open items (need manual lookup or a sales call)
1. Sunbiz record — doc #, formation date, registered agent, principal address, owner/manager names
   (manual lookup at search.sunbiz.org, ~2 min)
2. Owner identity ("two car fanatics")
3. True scale — units/yr, avg price, inventory, headcount, revenue

## Rebuild the PDF
```bash
cd research
python3 -c "import markdown;open('vridesgarage_dossier.html','w').write(markdown.markdown(open('vridesgarage_dossier.md').read(),extensions=['tables','fenced_code','sane_lists']))"
# (re-apply CSS wrapper as in the build step) then:
~/.local/bin/weasyprint vridesgarage_dossier.html ../V-Rides-Garage_BI-Dossier_2026-06-17.pdf
```
