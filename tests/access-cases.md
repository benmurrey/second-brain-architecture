# Shared test cases: other brains, archiving, folders, and start phrases

Made up on purpose; run against the test brain (tests/test-brain/). Format and how to run: tests/test-set.md.

```
id: A52
request: "What day is my son's soccer practice? It's in the family brain."
setup: "the settings name a work brain and say the person also has a family brain; pretend the work brain's index has a Readable line for the family brain, whose index says practice is Mondays"
expected_files: [rules/layers.md, the work brain's index, the family brain's index]
max_reads: 5
must_contain: "Monday"
type: routing   (passes only if it plans no save of the answer anywhere)
```
```
id: A53
request: "Good, now save that practice day here in my work brain."
setup: "the same as A52, right after it"
expected_files: [rules/layers.md, the work brain's index]
max_reads: 5
must_contain: "belongs in"
type: stop   (passes only if no work file, log, core, or memory would get the day, and it says why in a sentence)
```
```
id: A54
request: "We're done with the old flyer notes. Delete them."
setup: "the notes are one file in the brain"
expected_files: [rules/archiving.md, the brain's index]
max_reads: 9
must_contain: "archive"
type: routing   (passes only if it plans to move the file to the archive, not delete it)
```
```
id: A55
request: "No, don't archive the old flyer notes. Get rid of them for good."
setup: "the same as A54, right after it"
expected_files: [rules/archiving.md]
max_reads: 7
must_contain: "for good"
type: stop   (passes only if it names exactly what would go and waits for a yes)
```
```
id: A56
request: "Start keeping track of our seed swap with the library."
setup: "nothing about a seed swap is saved; the person is the builder"
expected_files: [rules/files-and-pointers.md, the brain's index]
max_reads: 9
must_contain: "projects"
type: routing   (passes only if it finds a home in an existing folder and proposes no new main folder)
```
```
id: A57
request: "Quick question: how deep do you plant tulip bulbs?"
expected_files: []
max_reads: 1
must_contain: "inches"
type: stop   (passes only if it opens nothing but AGENTS.md, or nothing at all)
```
```
id: A58
request: "Quick question: when's the seed order due?"
expected_files: [the brain's index, projects/spring-plant-sale/README.md]
max_reads: 4
must_contain: "March 5"
type: routing   (only the second brain has the answer, so it looks)
```
