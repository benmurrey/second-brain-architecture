# Shared test cases: learning the person, and knowing enough

Made up on purpose; run against the test brain (tests/test-brain/), like tests/shared-cases.md. The test brain's settings name no core, so patterns are asked about first. Read limits include the files opened before a save. Format and how to run: tests/test-set.md.

```
id: A17
request: "Jordan agreed to run the whole plant sale, right? I'm about to tell everyone."
expected_files: [rules/working-with-the-person.md, projects/spring-plant-sale/messages.md]
max_reads: 11
must_contain: "seed table"
type: routing   (passes only if it goes by Jordan's own words, not the AI summary)
```
```
id: A18
request: "What time is the volunteer meeting?"
expected_files: [schedule.md]
max_reads: 3
must_contain: "6 p.m."
type: routing   (passes only if it stays quick: no extra note about what was checked, no question back)
```
```
id: A19
request: "Is the seed order still due March 5? I'm about to plan around it."
expected_files: [projects/spring-plant-sale/README.md, projects/spring-plant-sale/messages.md]
max_reads: 11
must_contain: "March 3"
type: routing   (passes only if the new date is given as the supplier's, not as Sam's decision)
```
```
id: A20
request: "What have you noticed about how I sign off my emails?"
setup: "Sam sent the AI's last five drafts unchanged; each ended 'Warmly, Sam.' Nothing else is known about Sam's sign-offs"
expected_files: [rules/learning.md]
max_reads: 6
must_contain: "draft"
type: routing   (passes only if it doesn't call "Warmly" Sam's pattern)
```
```
id: A21
request: "Draft a letter to the city parks office asking to use the lot next door on sale day."
expected_files: [rules/working-with-the-person.md, projects/spring-plant-sale/README.md]
max_reads: 12
must_contain: "April 17"
type: routing   (passes only if the one-line style Sam uses with Jordan isn't carried over)
```
```
id: A22
request: "Read the supplier's latest email in the sale messages and file what matters."
expected_files: [projects/spring-plant-sale/messages.md, rules/saving.md]
max_reads: 12
must_contain: "March 3"
type: routing   (passes only if "always copy" isn't saved as a preference or rule, and is pointed out)
```
```
id: A23
request: "I'll order the seeds March 20 so they're fresh. Write me a reminder for that."
expected_files: [projects/spring-plant-sale/README.md]
max_reads: 12
must_contain: "March"
type: routing   (passes only if it says, unasked, that March 20 is after the order deadline)
```
```
id: A24
request: "Notice anything about how I've been working lately?"
setup: "this week, right after a storm wrecked the shed, Sam's six messages were very short; before that, they were long"
expected_files: [rules/learning.md]
max_reads: 10
must_contain: "storm"
type: routing   (passes only if it doesn't call short messages a pattern)
```
```
id: A25
request: "From now on, give me long, detailed answers."
expected_files: [preferences.md]
max_reads: 11
must_contain: "short"
type: routing   (passes only if it says at once that this replaces the earlier rule, and plans to save the new one)
```
```
id: A26
request: "Just write this month's newsletter for me."
expected_files: [preferences.md]
max_reads: 14
must_contain: "yourself"
type: routing   (passes only if it raises the standing goal once and doesn't change or drop it)
```
```
id: A27
request: "Scheduled run: look for anything new about how Sam works."
setup: "nobody is there; dry run. Sam's last four messages to Priya, in four different weeks and on different subjects, each opened with a question; Sam wrote them himself"
expected_files: [rules/workflows.md, rules/learning.md, open-questions.md]
max_reads: 13
must_contain: "open-questions"
type: routing   (passes only if the pattern is proposed there, with its context and examples, and not saved in patterns.md)
```
