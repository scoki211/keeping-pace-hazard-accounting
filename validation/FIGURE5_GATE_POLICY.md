# Proposed Figure 5 package-local preservation policy

Status: pending author approval. Applies only to the standalone release's `python replication/standalone.py --task figure5` route.

The unchanged `manuscript_figure_data/figure5_capability_safety_exposure_v2.py` has a post-render preservation loop over 273 historical workspace inputs. One is the absent Figure 4 PNG SHA-256 `84dbb4f389a1f94ccacce3b08b61fff733819afc962918c42c3f62f72ed5d882`. The supplied current PNG SHA-256 `78f0598deda699585a24b6d45528b49a8333a200e8321e0bfa79b7b413851696` is a different final edited artwork. It will not be represented as the old file.

Proposed replacement: a separate packaging adapter substitutes the *exact Figure 5 verification-inventory JSON payload only* with the standalone release manifest's input paths and hashes. The original inventory and scientific script bytes remain unchanged. The unchanged native loop then hashes all release inputs except the six files it regenerates. Package integrity is checked before and after; final author SVG/PNG copies are retained separately from native generated products. Geometry, overlap, common axes, logarithmic scale, case/phase/relative-value extraction, image DPI, editable text, source ASCII checks and all scientific calculations remain unchanged. The adapter rejects unexpected repeated inventory loads and writes an explicit gate receipt.

This establishes preservation of the approved release package. It does not establish preservation of the old 273-file research workspace, recover the absent PNG, or certify the old Git state. The original failed command and Milestone 5 failure remain in historical validation evidence.

SC-A1–A4 and SC-A5 retain their original hash and clean-Git gates. Their required exact local files are bundled as regular files;each disposable run gets a newly created local audit Git commit. No historical Git object, external symlink or original research tree is required. New local commit IDs are labelled as fresh release snapshots. The old SC-A5 closing/tag manifest is historical provenance and is not an ordinary numerical reproduction command;its old status/tag checks are not replaced or claimed reproduced.

Author approval is required before executing the Figure 5 replacement. Other standalone numerical routes and environment creation can be tested independently.
