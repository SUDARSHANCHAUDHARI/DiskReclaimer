#!/usr/bin/env python3
"""
disk_reclaimer.py — DiskReclaimer (SudarshanTechLabs)

Finds regenerable build/dependency dirs across your repos and reports how much space they
use. Dry-run by default; --purge deletes them (they rebuild). Stdlib only.

Targets: node_modules, build, .gradle, DerivedData, Pods, .next, dist, .dart_tool

Usage:
  python3 disk_reclaimer.py                 # scan + report (dry-run), current folder
  python3 disk_reclaimer.py --root PATH
  python3 disk_reclaimer.py --purge         # delete after showing + typed 'yes' (skips git-tracked dirs)
  python3 disk_reclaimer.py --purge --yes   # no prompt
  python3 disk_reclaimer.py --about
"""
import os
import sys
import shutil
import argparse
import subprocess
from pathlib import Path
from collections import defaultdict

TARGETS = {"node_modules", "build", ".gradle", "DerivedData", "Pods", ".next", "dist", ".dart_tool"}
W, B, DIM, G, Y, R = "\033[0m", "\033[1m", "\033[90m", "\033[32m", "\033[33m", "\033[31m"
ABOUT = ("\n  DiskReclaimer v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. MIT License.\n  sunny.sudarshan@gmail.com\n")


def dir_size_kb(path: Path) -> int:
    try:
        out = subprocess.run(["du", "-sk", str(path)], capture_output=True, text=True, timeout=60).stdout
        return int(out.split("\t")[0])
    except (OSError, subprocess.TimeoutExpired, ValueError):
        return 0


def find_targets(root: Path):
    hits = []
    for dp, dn, _ in os.walk(root):
        keep = []
        for d in dn:
            if d in TARGETS:
                hits.append(Path(dp) / d)  # record, don't descend
            else:
                keep.append(d)
        dn[:] = keep
    return hits


def is_tracked(path: Path) -> bool:
    """True if git tracks any file under path (a committed build/ or dist/ is not regenerable)."""
    try:
        out = subprocess.run(["git", "-C", str(path), "ls-files"], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return True  # can't tell — don't delete
    return bool(out.stdout.strip())


def human(kb: int) -> str:
    if kb >= 1024 * 1024:
        return f"{kb/1024/1024:.1f} GB"
    if kb >= 1024:
        return f"{kb/1024:.0f} MB"
    return f"{kb} KB"


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="DiskReclaimer — purge regenerable build dirs")
    ap.add_argument("--root", default=str(Path.cwd()), help="folder to scan (default: current folder)")
    ap.add_argument("--purge", action="store_true", help="delete the found dirs")
    ap.add_argument("--yes", action="store_true", help="skip the purge confirmation prompt")
    ap.add_argument("--top", type=int, default=20)
    a = ap.parse_args()
    root = Path(a.root)

    print(f"\n{B}  DiskReclaimer — scanning {root.name}…{W}")
    hits = find_targets(root)
    sized = [(p, dir_size_kb(p)) for p in hits]
    sized.sort(key=lambda x: -x[1])
    by_type = defaultdict(lambda: [0, 0])  # name -> [count, kb]
    total = 0
    for p, kb in sized:
        by_type[p.name][0] += 1
        by_type[p.name][1] += kb
        total += kb

    print(f"  {B}{len(hits)} dirs · {human(total)} reclaimable{W}\n")
    print(f"  {B}By type{W}")
    for name, (cnt, kb) in sorted(by_type.items(), key=lambda x: -x[1][1]):
        print(f"    {name:<14} {cnt:>4} dirs   {human(kb):>10}")
    print(f"\n  {B}Largest{W}")
    for p, kb in sized[:a.top]:
        rel = str(p).replace(str(root) + "/", "")
        print(f"    {human(kb):>10}  {DIM}{rel}{W}")

    if not a.purge:
        print(f"\n  {DIM}Dry-run. Re-run with --purge to delete (all regenerable).{W}\n")
        return
    doomed = []
    for p, kb in sized:
        if is_tracked(p):
            print(f"    {Y}skip (git-tracked files): {p}{W}")
        else:
            doomed.append((p, kb))
    if not a.yes:
        try:
            ans = input(f"\n  Delete {len(doomed)} dirs ({human(sum(kb for _, kb in doomed))})? Type 'yes': ")
        except EOFError:
            ans = ""
        if ans.strip() != "yes":
            print("  Aborted — nothing deleted.\n"); return
    print(f"\n  Purging {len(doomed)} dirs…")
    freed = 0
    for p, kb in doomed:
        try:
            shutil.rmtree(p)
            freed += kb
        except OSError as e:
            print(f"    {R}✗ {p}: {e}{W}")
    print(f"  {G}Freed {human(freed)}.{W}\n")


if __name__ == "__main__":
    main()
