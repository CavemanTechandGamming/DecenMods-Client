# Known issues — DecenMod Desktop

These are **acknowledged limitations** the maintainers intend to improve. They set expectations and help avoid duplicate bug reports. For supported scope, see the [README](README.md).

---

| # | Issue | What's going on |
|---|--------|------------------|
| **1** | **No live downloads yet** | The Downloads pane uses mock progress data so the UI can be built first. Real install / P2P transfer is not wired. |
| **2** | **OS protocol registration not installed** | The client can parse `decenmod://` links from argv or `--protocol`, but Windows / macOS / Linux scheme registration is still a packaging step. |
| **3** | **Website handoff unproven** | Local end-to-end with the DecenMod Website (browser → companion) is still the near-term product gate. The client repo is public; real site handoff is not done yet. |
