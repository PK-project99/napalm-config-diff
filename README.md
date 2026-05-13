# NAPALM Config Diff Tool

Compares a desired config against a live Cisco IOS XR device and shows what would change — without committing anything.

## Requirements
```
pip install napalm
```

## Setup
1. Update credentials in `napalm_config.py` (hostname, username, password)
2. Edit `desired_config.txt` with your intended config changes (IOS XR syntax)

## How to run
```
python napalm_config.py
```

## Sample output
```
--- 
+++ 
@@ -89,11 +89,11 @@
 interface GigabitEthernet0/0/0/0
- description Link to PE2
+ description NAPALM_TEST
 interface GigabitEthernet0/0/0/1
- description LAN-Core-Switch
+ description NAPALM_TEST_2
```
`-` = current config on device · `+` = what would change
![alt text](image-1.png)
## Concepts used
- NAPALM vendor-agnostic network automation
- Config staging and diff with `load_merge_candidate()` and `compare_config()`
- Safe pre-change validation with `discard_config()`
- `try/except/finally` for guaranteed connection cleanup