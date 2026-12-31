# C&C Drywall media handoffs

[Lifecycle and status definitions](../AGENTS.md#handoff-lifecycle) · [CI checks](../AGENTS.md#continuous-integration)

Status describes the linked scope on `main`. Confirm deployment or store availability separately.

| Topic | Status | Where to resume |
| --- | --- | --- |
| [Project albums](../README.md#project-folders) | Implemented | Check the album, public approval and unique output names before adding a photo. |
| [Website inventory](../INVENTORY.md) | Implemented | Compare image IDs with [website.json](../website.json) and run `python .github/check_media.py`. |
| [Publishing](../README.md#publishing) | Implemented | Check the refresh job and confirm the Pages result separately after an authorized photo change. |
