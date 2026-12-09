# Step 6 Pre-Entry Checklist

Audit date: 2026-08-12

## Software gate

- [x] Packaging metadata exists
- [x] Editable installation works
- [x] Clean Python import works after editable install
- [x] Full test suite passes
- [x] Technology namespace is unified through explicit mapping
- [x] Technology card and Step 5 resource registry conflicts are resolved
- [x] Mode A blocks Mode B-only switches
- [x] Pending parameters remain explicit nulls where required

## Scientific gate

- [x] Published demand anchors remain immutable
- [x] H2 route demand and electrolysis electricity remain separated
- [x] SEC and route resource intensities remain separated
- [x] Production and capacity remain separated
- [ ] Route CAPEX acquired
- [ ] Route FOM acquired
- [ ] Route VOM acquired
- [ ] Real technology-wise capacity acquired
- [ ] Real asset vintages acquired
- [ ] BF-BOF coking coal intensity acquired
- [ ] Coal-DRI coal intensity acquired
- [ ] Scrap-EAF gross scrap charge acquired
- [ ] Ore intensity confirmations acquired

## Gate decision

Step 6 may begin **only as external data acquisition and registration**.

Step 6 may **not** be described as scientifically complete, and MILP/ML work should remain deferred until the unchecked external-data items above are resolved or explicitly bounded.
