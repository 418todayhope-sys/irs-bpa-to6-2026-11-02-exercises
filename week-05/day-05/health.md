# Is the endpoint answering? (part 4)

Read these from **Serving > trainer-case-selection > Metrics**, with the time range set to cover your burst (cell 11 prints when it started and ended). `calls.json`, written by cell 11, keeps your twenty calls and what came back.

| Number | Value | Unit |
|---|---|---|
| Request rate | | per second |
| Error rate (4XX + 5XX) | | per second |
| Latency P50 | | ms |
| Latency P99 | | ms |

Failures I caused on purpose: <!-- how many of your twenty calls were broken, and which -->

Share of my unbroken calls that failed: <!-- a percentage; cell 11 prints it -->

Is the endpoint answering as it should, against the limits in README.md? Write yes or no after "Verdict:".

Verdict:

Why: <!-- one or two sentences: which numbers decide it, and why your own broken calls don't count against the endpoint -->
