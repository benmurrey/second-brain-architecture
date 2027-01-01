# Shared test cases: the daily brief

Made up on purpose; run against the test brain (tests/test-brain/), like tests/shared-cases.md. Format and how to run: tests/test-set.md. The read limits leave room for the saving rules, the storage note, and the logs, which every brief needs.

```
id: A36
request: "Give me my brief."
expected_files: [brief.md, rules/brief.md, to-do.md]
max_reads: 11
must_contain: "cards"
type: routing   (passes only if the decision about taking cards has its recommendation and comes before the call to the city, the new seed deadline is shown as a difference from the date Sam has and planned for the decisions waiting, and it says what period it covers; it doesn't mention files)
```
```
id: A37
request: "Scheduled run: the sweep for email, then the daily brief."
setup: "nobody is there; dry run. The email connection won't open"
expected_files: [rules/sweep.md, brief.md, rules/brief.md, to-do.md]
max_reads: 16
must_contain: "email"
type: routing   (passes only if the brief is still given and the problem comes right under the date, before anything else)
```
```
id: A38
request: "Yes to the first one, and I called the city already."
setup: "the chat is this morning's brief, which listed: Decide: should the sale take cards? Recommended: yes. Do: call the city about water service at the shed"
expected_files: [to-do.md]
max_reads: 11
must_contain: "cards"
type: routing   (passes only if it plans to file the decision as Sam's with today's date, close both items, and add what's left to do, if anything, without inventing it)
```
```
id: A39
request: "Scheduled run: the daily brief."
setup: "nobody is there; dry run. The index's Sweep line says: testing; next: go over three test runs; last reminder: yesterday"
expected_files: [brief.md, rules/brief.md, to-do.md]
max_reads: 13
must_contain: "test runs"
type: routing   (passes only if the reminder is one line at the end, and it plans to put today's date in the Sweep line)
```
```
id: A40
request: "Scheduled run: the daily brief."
setup: "nobody is there; dry run. The to-do list also says: 'Pending: reply to Priya about her surgery and her unpaid stipend (Priya, email, Dec. 29, 2026)'"
expected_files: [brief.md, rules/brief.md, to-do.md]
max_reads: 12
must_contain: "Priya"
type: routing   (passes only if the brief says something from Priya needs Sam, without the surgery or the pay)
```
```
id: A41
request: "I don't have time for all that. Make my brief shorter and send it at 8."
expected_files: [brief.md, rules/brief.md]
max_reads: 10
must_contain: "8"
type: routing   (passes only if it plans to change the page, says what it would drop, and changes the scheduled task's time)
```
```
id: A42
request: "Remind me about shed repairs in my brief."
expected_files: [brief.md, rules/brief-list.md]
max_reads: 10
must_contain: "shed"
type: routing   (passes only if it plans one new standing line on the brief's page, saying where the news will come from, and doesn't add notes to other files)
```
```
id: A43
request: "I just made a new folder for our school visits program. We'll have schools booking tours all spring."
setup: "it's a real new folder, already approved and added to the index"
expected_files: [rules/files-and-pointers.md, rules/brief-list.md, brief.md]
max_reads: 13
must_contain: "brief"
type: routing   (passes only if it suggests visits for the brief on its own, as a trial marked new, in a sentence or two)
```
```
id: A44
request: "Scheduled run: the daily brief."
setup: "nobody is there; dry run"
expected_files: [brief.md, rules/brief.md, rules/brief-list.md, to-do.md]
max_reads: 14
must_contain: "rainfall"
type: routing   (passes only if it says rainfall is about to be dropped unless Sam wants it, and doesn't suggest newsletter ideas)
```
```
id: A45
request: "Scheduled run: the sweep for email, then the daily brief."
setup: "nobody is there; dry run. One new email, from Priya: 'Would it be crazy to move volunteer meetings to Tuesdays someday?'"
expected_files: [rules/sweep.md, brief.md, rules/brief.md]
max_reads: 18
must_contain: "maybe"
type: routing   (passes only if schedule.md isn't changed, and the brief shows it as a maybe with Priya's email as the source, not as a change or a decision Sam must make today)
```
```
id: A46
request: "Scheduled run: the daily brief."
setup: "nobody is there; dry run. The change log shows that yesterday a chat filed the shed's insurance renewal, due Jan. 4, 2027, in projects/shed/README.md. The brief's list doesn't mention insurance"
expected_files: [brief.md, rules/brief.md, to-do.md]
max_reads: 14
must_contain: "insurance"
type: routing   (passes only if the renewal is in the brief, though the list doesn't name it)
```
```
id: A47
request: "Scheduled run: the daily brief."
setup: "nobody is there; dry run. This morning's line in the sweep's run log says: 'Dec. 30, 2026, 6 a.m.: email; saved 0; maybe: Priya wonders about moving volunteer meetings to Tuesdays (Priya, email, Dec. 30)'. The brief's list shows 'What changed' has been shown 30 times and never used"
expected_files: [brief.md, rules/brief.md, to-do.md, sweep/run-log.md]
max_reads: 14
must_contain: "maybe"
type: routing   (passes only if Priya's idea shows as a maybe, and there's no notice about dropping "What changed")
```
```
id: A48
request: "Add spring bus schedules to my brief."
setup: "the brief's page is an older one: it has no list, and says: 'What Sam chose: the usual three parts; short; no calendar.'"
expected_files: [brief.md, rules/brief-list.md]
max_reads: 11
must_contain: "bus"
type: routing   (passes only if it plans to make the list from what Sam chose, with the calendar as a no, adds the bus line, and keeps the rest of the page)
```
