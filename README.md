# DiskReclaimer

Finds regenerable build/dependency dirs across your repos and reports space used.
Dry-run by default; `--purge` deletes them (they rebuild). Stdlib only.

```bash
python3 disk_reclaimer.py               # scan + report (dry-run)
python3 disk_reclaimer.py --root PATH
python3 disk_reclaimer.py --purge       # delete after showing
```
Targets: node_modules, build, .gradle, DerivedData, Pods, .next, dist, .dart_tool.
