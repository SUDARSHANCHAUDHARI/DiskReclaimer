<h1 align="center">DiskReclaimer</h1>

<p align="center">Finds regenerable build/dependency dirs across your repos and reports how much space they use</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Finds regenerable build/dependency dirs across your repos and reports how much space they use. Dry-run by default; --purge deletes them (they rebuild). Stdlib only. Targets: node_modules, build, .gradle, DerivedData, Pods, .next, dist, .dart_tool

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="DiskReclaimer screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/DiskReclaimer.git
cd DiskReclaimer
```

## Usage

```bash
python3 disk_reclaimer.py                 # scan + report (dry-run), default root
python3 disk_reclaimer.py --root PATH
python3 disk_reclaimer.py --purge         # delete after showing (regenerable dirs)
python3 disk_reclaimer.py --about
```

## Requirements

- Python 3 (standard library only — no dependencies)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**DiskReclaimer** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
