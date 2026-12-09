import csv, yaml, os

# Check COAL_DRI_CHARGE_EVIDENCE.csv for 100% scrap claims on DRI routes
with open('COAL_DRI_CHARGE_EVIDENCE.csv', 'r', newline='') as f:
    rows = list(csv.DictReader(f))
    print('=== COAL_DRI_CHARGE_EVIDENCE.csv ===')
    for r in rows:
        if r['route'] in ('Coal-DRI-EAF', 'Coal-DRI-IF', 'NG-DRI-EAF', 'H2-DRI-EAF'):
            dri = float(r['value_dri_share'])
            scrap = float(r['value_scrap_share'])
            print(f'  {r["evidence_id"]}: route={r["route"]}, DRI={dri}, scrap={scrap}')
            if scrap >= 1.0:
                print(f'    *** WARNING: 100%+ scrap share on DRI route!')
            if dri <= 0.0:
                print(f'    *** WARNING: zero DRI share on DRI route!')

# Check FINAL_MASTER_EVIDENCE_DATA.csv for Ludhiana entries
with open('FINAL_MASTER_EVIDENCE_DATA.csv', 'r', newline='') as f:
    rows = list(csv.DictReader(f))
    print()
    print('=== FINAL_MASTER_EVIDENCE_DATA.csv - Ludhiana entries ===')
    for r in rows:
        check_fields = [r.get('gap',''), r.get('parameter',''), r.get('notes','')]
        if 'ludhiana' in (c.lower() for c in check_fields):
            print(f'  evidence_id={r.get("evidence_id","")}, gap={r.get("gap","")}, parameter={r.get("parameter","")[:50] if r.get("parameter") else ""}, notes excerpt: {str(r.get("notes",""))[:100]}')

# Check evidence ledger for TATA_LUDHIANA entries
with open('FINAL_EVIDENCE_LEDGER.csv', 'r', newline='') as f:
    ledger_rows = {r['parameter_id']: r for r in csv.DictReader(f)}
    print()
    print('=== FINAL_EVIDENCE_LEDGER.csv - TATA_LUDHIANA entries ===')
    for pid in ('TATA_LUDHIANA_EAF_CAPEX', 'TATA_LUDHIANA_DERIVED_CAPEX'):
        if pid in ledger_rows:
            r = ledger_rows[pid]
            print(f'  {pid}: gap={r["gap"]}, scope={r["scope"][:80]}, notes excerpt: {r["notes"][:80]}')

# Check SCRAP_EAF_EVIDENCE.csv for DRI references
with open('SCRAP_EAF_EVIDENCE.csv', 'r', newline='') as f:
    sr = list(csv.DictReader(f))
    print()
    print('=== SCRAP_EAF_EVIDENCE.csv - DRI references ===')
    for r in sr:
        notes_lower = r.get('notes','').lower()
        if 'dri' in (r.get('evidence_id','').lower() + notes_lower):
            print(f'  {r["evidence_id"]}: {notes_lower[:80]}')

# Check CHANGELOG for the Phase 25M guardrail
with open('CHANGELOG.md', 'r') as f:
    text = f.read()
    if 'PHASE 25M' in text:
        print()
        print('=== CHANGELOG - PHASE 25M ===')
        idx = text.find('PHASE 25M')
        print(text[idx:idx+800])

# Check webapp scenarios for any 100% scrap DRI inference
with open('webapp/app/scenarios.py', 'r') as f:
    text = f.read()
    print()
    print('=== webapp/app/scenarios.py - 100% scrap references ===')
    for line_no, line in enumerate(text.split('\n'), 1):
        if '100%' in line and 'scrap' in line.lower():
            print(f'  Line {line_no}: {line.strip()}')

# Check build_backend_inventory.py for any DRI/EAF mixing
with open('build_backend_inventory.py', 'r') as f:
    text = f.read()
    print()
    print('=== build_backend_inventory.py - DRI/EAF references ===')
    for line_no, line in enumerate(text.split('\n'), 1):
        stripped = line.strip()
        if any(x in stripped for x in ['DRI', 'EAF', 'scrap']):
            # Filter out comments and 'no/not' statements
            comment_idx = stripped.find('#')
            if comment_idx >= 0:
                stripped = stripped[:comment_idx].strip()
            if stripped and not any(x in stripped.lower() for x in ['no ', 'not ', 'ndef']):
                print(f'  Line {line_no}: {stripped[:120]}')

# Check parameter_source_of_truth.md for any problematic mappings
print()
print('=== Done ===')