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
