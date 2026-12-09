# Extract from a draft board paper (synthetic)

> **AI is already everywhere in our sector.** 91% of freight forwarders use AI, and 54% of our own staff already use it, although IT reports only 19%. The documentation pilot showed that staff save over a quarter of their document time. We propose a company-wide licence for the document assistant.

## Where each figure came from

| Figure | Source | What was asked or recorded |
|---|---|---|
| 91% | an industry survey run by a software vendor that sells AI tools to forwarders | invitations sent to 1,400 forwarding firms on the vendor's webinar mailing list; 220 firms answered; 200 answered "yes" to "Has your firm tried at least one AI tool?" |
| 54% | Najaib's own staff pulse survey, last month | sent to all 1,180 staff; answers in `staff.csv` (`pulse_answered`, `pulse_used_ai_last_month`): "Did you use any AI tool for work in the last month?" |
| 19% | IT's licence logs for the company's approved assistant | `staff.csv` (`weeks_active_last_4`, `sessions_last_30_days`): IT counts a user as active when they had a session in each of the last four weeks |
| "over a quarter" | the documentation pilot | `pilot.csv`: 80 documentation clerks were assigned at random, 40 to the assistant and 40 to the usual process, for four weeks. Minutes per document were measured from the document system before and during the pilot; the assistant group also answered "How much of your document time did the assistant save?" |
