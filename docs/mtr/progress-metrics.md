# MTR progress measurement snapshot — 26 December 2026

## Board-based throughput and burndown
The December 25 PA2 report records 17 Done cards of 21. The student provided three
YouTrack screenshots on December 26 showing 18 Done, 2 Development, 1 Queue
(21 total, other columns zero). KVC-20 moved to Done. For the fixed original
21-card scope, observed throughput = 18 − 17 = **1 resolved issue** across
the observed interval; remaining work = 4 → 3 (25% reduction in remaining
card count). Completion ratio = 18/21 = 85.7%, a count of project cards including
research and documentation, not a product percentage.

No story point estimates, completed sprint history, or daily history were
provided. Report issue throughput as the Kanban velocity proxy; do not present
an invented story-point velocity or interpolated actual daily observations.
Use the two actual snapshot dates for the observed burndown; plot any future
target as planned only. New MTR cards, if confirmed, are a scope addition and
must be tracked separately from the 21-card baseline.

## Plan baseline (PA2)
The 150-hour course workload was an allocation estimate, not a timesheet.
The W1–W4 plan allocated 60 h, W5 adds 18 h, W6 adds 17 h, W7 adds 15 h.
The W5 plan emphasized ASR comparison and frozen protocol. Work sequencing
changed: actual command service and desktop were implemented earlier than the
W6–W8 planning slots; held-out speech evaluation and latency verification remain
open. Preserve the original nominal scope and move voice verification to the
next available testing session before MTR submission.

## Variance definitions and unconfirmed inputs
Use the MTR W5 target gate from the assignment, not a claimed calendar week.
Planned value (PV) at the W5 gate = 15+15+15+15+18 = 78 budgeted hours.
For a provisional effort-weighted earned-value proxy, use binary milestone
credit (only fully evidenced exit artifacts earn their planned hours):
W1–W4 PA1/PA2 package = 60 h; W7 desktop alpha = 15 h (KVC-20 Done,
real GUI screenshot); W5 model comparison/frozen benchmark and W6, W8–W10
milestones = 0 h until their complete acceptance evidence exists.
Estimated EV = 75 budgeted h and SV = EV − PV = −3 budgeted h at the W5 gate;
SPI = 75/78 ≈ 0.96. This is a retrospective milestone-based proxy, not
recorded work hours or a calendar delay. It credits early desktop alpha
while not counting partially finished adjacent stages twice.

Incremental EV after PA2 = 15 budgeted h. To calculate effort-based CV for
this interval, use 15 − actual post-PA2 effort (hours reported by the student).
Do not equate this effort proxy to KZT. Actual cost and incremental cash
variance require confirmed project-specific spending and a cash baseline;
the PA2 forecast used existing equipment and unpaid student time.
The 20,000 KZT worst-case contingency and 5,000 KZT expected risk exposure
are neither actual spending nor earned value. Record actual hours and costs
before completing the report.

## Confirmed follow-up (26 December)
The student created four extra MTR cards (KVC-22–25). The latest board shows
19 Done, 4 Development, 2 Queue, total 25. Original scope still has 18 Done of
21 and 3 open; added MTR scope has 1 Done (KVC-22), 2 Development and 1 Queue.
Total card completion is now 19/25 = 76.0%; the decrease from 85.7% at the
21-card snapshot reflects scope expansion, not reverted completed work.
Overall observed throughput since PA2 = 19 − 17 = 2 cards (one original
and one newly added); no story point or complete sprint history exists.
The chart separately shows original-scope open cards and expanded-scope open
cards with a third observed snapshot. The two December 26 snapshots are
within the same day and are not equal time intervals.

Student-estimated actual post-PA2 effort = 5–6 hours, midpoint 5.5 h;
no contemporaneous timesheet supplied. Using the provisional incremental
milestone EV = 15 budgeted hours, effort-based CV = EV − AC = +9 to +10 h
(midpoint +9.5 h). This is an effort proxy, not monetary earned-value CV.
The student reports 0 KZT incremental project-specific spend. With a working
zero-incremental-cash baseline (existing laptop, free tools; contingency excluded),
cash variance = 0 − 0 = 0 KZT. The 20,000 KZT contingency and 5,000 KZT
expected exposure remain risk estimates, not spent funds.

The student ran all 60 tests on Windows in 3.148 seconds (OK) and committed
23 changed files (d314a9b; 1410 insertions and 5 deletions). The branch
feature/mtr-prototype was pushed and tracks origin. No MTR tag, merge or
successful live spoken action is claimed at this snapshot.
