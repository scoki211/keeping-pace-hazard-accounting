# Validated release environment

The explicit `environment.yml` pins Python3.12.13,pip25.0.1 and all18 original validation-snapshot package versions. It also pins setuptools84.2.1 andwheel0.48.0,added by Conda's bootstrap rather than the original venv. The exact original pip snapshot is `requirements-validation-environment.txt`. The recreated environment's actual pip freeze,package-version metadata,platform facts and explicit Conda-runtime build snapshot are under `validation/`.

Environment creation from the final YAML succeeded in a fresh prefix. All18 original package versions match. Recreated Python is the conda-forge3.12.13 hd1323d7_1 build;the earlier venv used h8561d8f_0. The new native runs and exact comparisons validate the recreated environment,without attributing historical runs to it. `conda list --explicit` is retained only as the new runtime snapshot;the YAML was constructed explicitly and is not a parent-environment export.

Validated platform: macOS26.3.1 ARM64,one physical machine. Cross-platform compatibility is untested. Git supplied by the host is required for fresh audit snapshots;its path/version are recorded in validation platform tools. The only external executable needed for ordinary commands is Git in addition to the YAML environment and OS. Inkscape1.4.4 was used for final artwork inspection;ordinary exports copy final supplied SVGs and do not require it.

Earlier packaging-only interpreter claims remain in `provenance/packaging_snapshot_2026-11-03/` and historical handoffs. The manuscript-wide Python3.10.16 claim remains unsupported by the retained historical evidence.
