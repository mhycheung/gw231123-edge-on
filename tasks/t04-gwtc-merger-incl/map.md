# Map: Inclination at merger across the GWTC catalogue

<!-- The internal structure of this task, edited in place by the main agent after every
finished subtask: one node per subtask or line of attack, arrows for what depends on what,
and the status of each (active, done, failed, abandoned). A task with no internal structure
keeps a single node. The project graph is map/graph.md; this map shows what is inside the
task. -->

```mermaid
flowchart LR
  S1["S1 download + inventory: 282 files (done)"] --> S2["S2 reader, coverage, selection: 171 events, gate passed (done)"]
  S2 --> S3["S3 array 20931461: 170000 samples, 0 failed (done)"]
  S3 --> S4["S4 aggregate + plots: GW231123 rank 1 of 171 (done)"]
```
