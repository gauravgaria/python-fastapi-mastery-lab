# DSA curriculum

Python DSA practice for AI and backend interviews: **95 exercise groups** in 13 modules,
32 concept labs (`L`) and 63 problems (`Q`). It is a separate track from the
[hands-on curriculum](hands_on_curriculum.md) and the
[coding problems](../../coding_problems/README.md), which are unchanged.

See also the [source crosswalk](dsa_source_crosswalk.md), [progress](dsa_progress.md)
and [how to work on an exercise](../../dsa/README.md).

## Modules

| Module | Title | Labs | Problems | Budget |
| --- | --- | ---: | ---: | ---: |
| D01 | [Complexity and Python problem-solving](#d01) | 2 | 0 | 1 h |
| D02 | [Arrays and lists](#d02) | 1 | 3 | 1.5 h |
| D03 | [Strings](#d03) | 1 | 1 | 1 h |
| D04 | [Linked lists](#d04) | 4 | 4 | 3 h |
| D05 | [Stacks](#d05) | 1 | 3 | 1.5 h |
| D06 | [Queues and deque](#d06) | 1 | 3 | 2 h |
| D07 | [Searching](#d07) | 3 | 0 | 1.5 h |
| D08 | [Sorting](#d08) | 3 | 0 | 2.5 h |
| D09 | [Recursion](#d09) | 1 | 4 | 1.5 h |
| D10 | [Hashing](#d10) | 2 | 1 | 1.5 h |
| D11 | [Problem-solving patterns](#d11) | 0 | 19 | 6.5 h |
| D12 | [Trees](#d12) | 4 | 10 | 5 h |
| D13 | [Graphs](#d13) | 9 | 15 | 10 h |
| **Total** | | **32** | **63** | **38.5 h** |

The budget is a baseline for study and implementation. Allow 40–55 hours with debugging
and revision.

## Order

Follow D01 to D13, with one exception: do **D09.L01 before D08.L02** and before the
recursive tree traversals in D12. Reuse what you learned in P01 and P02 instead of
repeating syntax and object model basics.

## Priority

Priority is advice about order. Nothing in the bank is optional to the repository.

- **A**: the interview route below
- **B**: remaining foundations and common patterns
- **C**: circular lists, binary search on the answer, advanced tree DP, Bellman-Ford and
  Floyd-Warshall (inside D13.L04, itself B), spanning trees, state-space search, DAG paths
  and harder graph problems

## Interview route (first pass, about 12 hours)

Finish P01 and P02 first. Coding problems (C01–C20) have their own sessions and are not
counted here. This route is a first pass, not mastery, and is separate from the existing
backend sprint.

| Session | Minutes | Exercises | Sum of exercise estimates | Note |
| --- | ---: | --- | ---: | --- |
| S01 | 75 | D01.L01, D02.L01, D02.Q01, D02.Q03 | 105 | Take D01.L02 too if parsing and idioms feel unfamiliar. |
| S02 | 75 | D03.L01, D03.Q01, D10.L02, D10.Q01 | 105 | Link C04, C08 and C14. |
| S03 | 90 | D04.L01, D04.Q01, D11.Q06 | 70 |  |
| S04 | 90 | D05.L01, D05.Q02, D06.L01, D06.Q01 | 125 |  |
| S05 | 90 | D09.L01, D07.L02, D08.L02 | 145 | Start with merge sort; quicksort is the follow-up. |
| S06 | 105 | D11.Q01, D11.Q03, D11.Q09, D11.Q14 | 70 | Link C18 and C14. |
| S07 | 90 | D12.L01, D12.L02, D12.Q01, D12.Q04 | 135 |  |
| S08 | 105 | D13.L01, D13.L02, D13.L08, D13.Q02, D13.Q05 | 125 |  |
| **Total** | **720** | | **880** | |

The per-exercise estimates assume completing every part and add up to 14.7 hours
for these exercises. In a 12-hour pass, leave secondary parts for later and adjust to your
own speed. Fill missing prerequisites before attempting an exercise.

## Running tests

```bash
uv run pytest tests/dsa/d01 --target=questions -v   # your code, one module
uv run pytest tests/dsa/d01 --target=solutions -v   # reference, one module
uv run pytest tests/dsa --target=solutions          # the whole DSA bank
```

Under `--target=questions`, the structural tests in `tests/dsa/test_dsa_bank.py` pass
when you run all of `tests/dsa`; exercise tests fail until you implement them.

## D01

**Complexity and Python problem-solving.** Source PDF pages 1–19. Budget 1 h.

### D01.L01: Counting operations and growth rates

- Level: Beginner, 30 minutes, priority A
- Prerequisites: none
- Callables: `first_item`, `search_with_count`, `pair_comparisons`, `halving_steps`, `branching_calls`, `doubling_copies`, `expected_comparisons`
- Question: [dsa/questions/d01_complexity_python/d01_l01_operation_counts.py](../../dsa/questions/d01_complexity_python/d01_l01_operation_counts.py)
- Solution: [dsa/solutions/d01_complexity_python/d01_l01_operation_counts.py](../../dsa/solutions/d01_complexity_python/d01_l01_operation_counts.py)
- Tests: [tests/dsa/d01/test_d01_l01_operation_counts.py](../../tests/dsa/d01/test_d01_l01_operation_counts.py)
- Concept note: [dsa/concepts/d01_complexity_python.md](../../dsa/concepts/d01_complexity_python.md)
- Run: `uv run pytest tests/dsa/d01/test_d01_l01_operation_counts.py --target=questions -v`

### D01.L02: Input parsing and everyday Python idioms

- Level: Beginner, 30 minutes, priority B
- Prerequisites: D01.L01, P01.01, P01.04, P02.01
- Callables: `parse_numbers`, `numbered`, `pair_scores`, `even_squares`, `rank_names`, `min_max_total`, `solve`, `main`
- Question: [dsa/questions/d01_complexity_python/d01_l02_python_idioms.py](../../dsa/questions/d01_complexity_python/d01_l02_python_idioms.py)
- Solution: [dsa/solutions/d01_complexity_python/d01_l02_python_idioms.py](../../dsa/solutions/d01_complexity_python/d01_l02_python_idioms.py)
- Tests: [tests/dsa/d01/test_d01_l02_python_idioms.py](../../tests/dsa/d01/test_d01_l02_python_idioms.py)
- Concept note: [dsa/concepts/d01_complexity_python.md](../../dsa/concepts/d01_complexity_python.md)
- Run: `uv run pytest tests/dsa/d01/test_d01_l02_python_idioms.py --target=questions -v`

## D02

**Arrays and lists.** Source PDF pages 20–30. Budget 1.5 h.

### D02.L01: Python list versus typed array

- Level: Beginner, 45 minutes, priority A
- Prerequisites: D01.L01
- Callables: `make_int_array`, `payload_bytes`, `array_accepts`, `insert_at`, `delete_at`, `every_second_reversed`
- Question: [dsa/questions/d02_arrays_lists/d02_l01_lists_and_arrays.py](../../dsa/questions/d02_arrays_lists/d02_l01_lists_and_arrays.py)
- Solution: [dsa/solutions/d02_arrays_lists/d02_l01_lists_and_arrays.py](../../dsa/solutions/d02_arrays_lists/d02_l01_lists_and_arrays.py)
- Tests: [tests/dsa/d02/test_d02_l01_lists_and_arrays.py](../../tests/dsa/d02/test_d02_l01_lists_and_arrays.py)
- Concept note: [dsa/concepts/d02_arrays_lists.md](../../dsa/concepts/d02_arrays_lists.md)
- Run: `uv run pytest tests/dsa/d02/test_d02_l01_lists_and_arrays.py --target=questions -v`

### D02.Q01: Largest value without the built-in max

- Level: Beginner, 15 minutes, priority A
- Prerequisites: D02.L01
- Callables: `find_max`
- Question: [dsa/questions/d02_arrays_lists/d02_q01_maximum_without_max.py](../../dsa/questions/d02_arrays_lists/d02_q01_maximum_without_max.py)
- Solution: [dsa/solutions/d02_arrays_lists/d02_q01_maximum_without_max.py](../../dsa/solutions/d02_arrays_lists/d02_q01_maximum_without_max.py)
- Tests: [tests/dsa/d02/test_d02_q01_maximum_without_max.py](../../tests/dsa/d02/test_d02_q01_maximum_without_max.py)
- Concept note: [dsa/concepts/d02_arrays_lists.md](../../dsa/concepts/d02_arrays_lists.md)
- Run: `uv run pytest tests/dsa/d02/test_d02_q01_maximum_without_max.py --target=questions -v`

### D02.Q02: Count occurrences of a target

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D02.L01
- Callables: `count_occurrences`
- Question: [dsa/questions/d02_arrays_lists/d02_q02_count_occurrences.py](../../dsa/questions/d02_arrays_lists/d02_q02_count_occurrences.py)
- Solution: [dsa/solutions/d02_arrays_lists/d02_q02_count_occurrences.py](../../dsa/solutions/d02_arrays_lists/d02_q02_count_occurrences.py)
- Tests: [tests/dsa/d02/test_d02_q02_count_occurrences.py](../../tests/dsa/d02/test_d02_q02_count_occurrences.py)
- Concept note: [dsa/concepts/d02_arrays_lists.md](../../dsa/concepts/d02_arrays_lists.md)
- Run: `uv run pytest tests/dsa/d02/test_d02_q02_count_occurrences.py --target=questions -v`

### D02.Q03: Reverse a list in place with two pointers

- Level: Beginner, 15 minutes, priority A
- Prerequisites: D02.L01
- Callables: `reverse_in_place`
- Question: [dsa/questions/d02_arrays_lists/d02_q03_reverse_in_place.py](../../dsa/questions/d02_arrays_lists/d02_q03_reverse_in_place.py)
- Solution: [dsa/solutions/d02_arrays_lists/d02_q03_reverse_in_place.py](../../dsa/solutions/d02_arrays_lists/d02_q03_reverse_in_place.py)
- Tests: [tests/dsa/d02/test_d02_q03_reverse_in_place.py](../../tests/dsa/d02/test_d02_q03_reverse_in_place.py)
- Concept note: [dsa/concepts/d02_arrays_lists.md](../../dsa/concepts/d02_arrays_lists.md)
- Run: `uv run pytest tests/dsa/d02/test_d02_q03_reverse_in_place.py --target=questions -v`

## D03

**Strings.** Source PDF pages 31–41. Budget 1 h.

### D03.L01: Immutability, indexing, splitting and safe building

- Level: Beginner, 35 minutes, priority A
- Prerequisites: D01.L01, P01.01
- Callables: `normalize`, `positions`, `compare`, `split_fields`, `replace_at`, `initials`
- Question: [dsa/questions/d03_strings/d03_l01_string_operations.py](../../dsa/questions/d03_strings/d03_l01_string_operations.py)
- Solution: [dsa/solutions/d03_strings/d03_l01_string_operations.py](../../dsa/solutions/d03_strings/d03_l01_string_operations.py)
- Tests: [tests/dsa/d03/test_d03_l01_string_operations.py](../../tests/dsa/d03/test_d03_l01_string_operations.py)
- Concept note: [dsa/concepts/d03_strings.md](../../dsa/concepts/d03_strings.md)
- Run: `uv run pytest tests/dsa/d03/test_d03_l01_string_operations.py --target=questions -v`

### D03.Q01: Count vowels and consonants

- Level: Beginner, 25 minutes, priority A
- Prerequisites: D03.L01
- Variant of C03
- Callables: `count_vowels_and_consonants`
- Question: [dsa/questions/d03_strings/d03_q01_vowels_and_consonants.py](../../dsa/questions/d03_strings/d03_q01_vowels_and_consonants.py)
- Solution: [dsa/solutions/d03_strings/d03_q01_vowels_and_consonants.py](../../dsa/solutions/d03_strings/d03_q01_vowels_and_consonants.py)
- Tests: [tests/dsa/d03/test_d03_q01_vowels_and_consonants.py](../../tests/dsa/d03/test_d03_q01_vowels_and_consonants.py)
- Concept note: [dsa/concepts/d03_strings.md](../../dsa/concepts/d03_strings.md)
- Run: `uv run pytest tests/dsa/d03/test_d03_q01_vowels_and_consonants.py --target=questions -v`

## D04

**Linked lists.** Source PDF pages 42–121. Budget 3 h.

### D04.L01: Singly linked list

- Level: Beginner, 45 minutes, priority A
- Prerequisites: D02.L01
- Callables: `SinglyLinkedList` (prepend, append, insert, find, remove_value, pop_at)
- Question: [dsa/questions/d04_linked_lists/d04_l01_singly_linked_list.py](../../dsa/questions/d04_linked_lists/d04_l01_singly_linked_list.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_l01_singly_linked_list.py](../../dsa/solutions/d04_linked_lists/d04_l01_singly_linked_list.py)
- Tests: [tests/dsa/d04/test_d04_l01_singly_linked_list.py](../../tests/dsa/d04/test_d04_l01_singly_linked_list.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_l01_singly_linked_list.py --target=questions -v`

### D04.L02: Circular singly linked list

- Level: Intermediate, 30 minutes, priority C
- Prerequisites: D04.L01
- Callables: `CircularSinglyLinkedList` (prepend, append, insert, find, remove_value, pop_at)
- Question: [dsa/questions/d04_linked_lists/d04_l02_circular_linked_list.py](../../dsa/questions/d04_linked_lists/d04_l02_circular_linked_list.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_l02_circular_linked_list.py](../../dsa/solutions/d04_linked_lists/d04_l02_circular_linked_list.py)
- Tests: [tests/dsa/d04/test_d04_l02_circular_linked_list.py](../../tests/dsa/d04/test_d04_l02_circular_linked_list.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_l02_circular_linked_list.py --target=questions -v`

### D04.L03: Doubly linked list

- Level: Intermediate, 35 minutes, priority B
- Prerequisites: D04.L01
- Callables: `DoublyLinkedList` (backward, prepend, append, insert, find, remove_value, pop_at)
- Question: [dsa/questions/d04_linked_lists/d04_l03_doubly_linked_list.py](../../dsa/questions/d04_linked_lists/d04_l03_doubly_linked_list.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_l03_doubly_linked_list.py](../../dsa/solutions/d04_linked_lists/d04_l03_doubly_linked_list.py)
- Tests: [tests/dsa/d04/test_d04_l03_doubly_linked_list.py](../../tests/dsa/d04/test_d04_l03_doubly_linked_list.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_l03_doubly_linked_list.py --target=questions -v`

### D04.L04: Circular doubly linked list

- Level: Advanced, 30 minutes, priority C
- Prerequisites: D04.L02, D04.L03
- Callables: `CircularDoublyLinkedList` (backward, prepend, append, insert, find, remove_value, pop_at)
- Question: [dsa/questions/d04_linked_lists/d04_l04_circular_doubly_linked_list.py](../../dsa/questions/d04_linked_lists/d04_l04_circular_doubly_linked_list.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_l04_circular_doubly_linked_list.py](../../dsa/solutions/d04_linked_lists/d04_l04_circular_doubly_linked_list.py)
- Tests: [tests/dsa/d04/test_d04_l04_circular_doubly_linked_list.py](../../tests/dsa/d04/test_d04_l04_circular_doubly_linked_list.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_l04_circular_doubly_linked_list.py --target=questions -v`

### D04.Q01: Middle node of a linked list

- Level: Beginner, 10 minutes, priority A
- Prerequisites: D04.L01
- Callables: `find_midpoint`
- Question: [dsa/questions/d04_linked_lists/d04_q01_middle_node.py](../../dsa/questions/d04_linked_lists/d04_q01_middle_node.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_q01_middle_node.py](../../dsa/solutions/d04_linked_lists/d04_q01_middle_node.py)
- Tests: [tests/dsa/d04/test_d04_q01_middle_node.py](../../tests/dsa/d04/test_d04_q01_middle_node.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_q01_middle_node.py --target=questions -v`

### D04.Q02: Count the nodes of a circular list

- Level: Beginner, 10 minutes, priority C
- Prerequisites: D04.L02
- Callables: `count_circular_nodes`
- Question: [dsa/questions/d04_linked_lists/d04_q02_count_circular_nodes.py](../../dsa/questions/d04_linked_lists/d04_q02_count_circular_nodes.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_q02_count_circular_nodes.py](../../dsa/solutions/d04_linked_lists/d04_q02_count_circular_nodes.py)
- Tests: [tests/dsa/d04/test_d04_q02_count_circular_nodes.py](../../tests/dsa/d04/test_d04_q02_count_circular_nodes.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_q02_count_circular_nodes.py --target=questions -v`

### D04.Q03: Sum of a linked list

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D04.L01
- Callables: `sum_list`
- Question: [dsa/questions/d04_linked_lists/d04_q03_sum_list.py](../../dsa/questions/d04_linked_lists/d04_q03_sum_list.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_q03_sum_list.py](../../dsa/solutions/d04_linked_lists/d04_q03_sum_list.py)
- Tests: [tests/dsa/d04/test_d04_q03_sum_list.py](../../tests/dsa/d04/test_d04_q03_sum_list.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_q03_sum_list.py --target=questions -v`

### D04.Q04: Minimum and maximum of a linked list

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D04.L01
- Callables: `min_max`
- Question: [dsa/questions/d04_linked_lists/d04_q04_min_and_max.py](../../dsa/questions/d04_linked_lists/d04_q04_min_and_max.py)
- Solution: [dsa/solutions/d04_linked_lists/d04_q04_min_and_max.py](../../dsa/solutions/d04_linked_lists/d04_q04_min_and_max.py)
- Tests: [tests/dsa/d04/test_d04_q04_min_and_max.py](../../tests/dsa/d04/test_d04_q04_min_and_max.py)
- Concept note: [dsa/concepts/d04_linked_lists.md](../../dsa/concepts/d04_linked_lists.md)
- Run: `uv run pytest tests/dsa/d04/test_d04_q04_min_and_max.py --target=questions -v`

## D05

**Stacks.** Source PDF pages 122–138. Budget 1.5 h.

### D05.L01: A stack three ways

- Level: Beginner, 35 minutes, priority A
- Prerequisites: D04.L01
- Callables: `ListStack` (push, pop, peek, is_empty), `DequeStack` (push, pop, peek, is_empty), `LinkedStack` (push, pop, peek, is_empty)
- Question: [dsa/questions/d05_stacks/d05_l01_stack_implementations.py](../../dsa/questions/d05_stacks/d05_l01_stack_implementations.py)
- Solution: [dsa/solutions/d05_stacks/d05_l01_stack_implementations.py](../../dsa/solutions/d05_stacks/d05_l01_stack_implementations.py)
- Tests: [tests/dsa/d05/test_d05_l01_stack_implementations.py](../../tests/dsa/d05/test_d05_l01_stack_implementations.py)
- Concept note: [dsa/concepts/d05_stacks.md](../../dsa/concepts/d05_stacks.md)
- Run: `uv run pytest tests/dsa/d05/test_d05_l01_stack_implementations.py --target=questions -v`

### D05.Q01: Reverse text using an explicit stack

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D05.L01
- Variant of C01
- Callables: `reverse_with_stack`
- Question: [dsa/questions/d05_stacks/d05_q01_reverse_with_stack.py](../../dsa/questions/d05_stacks/d05_q01_reverse_with_stack.py)
- Solution: [dsa/solutions/d05_stacks/d05_q01_reverse_with_stack.py](../../dsa/solutions/d05_stacks/d05_q01_reverse_with_stack.py)
- Tests: [tests/dsa/d05/test_d05_q01_reverse_with_stack.py](../../tests/dsa/d05/test_d05_q01_reverse_with_stack.py)
- Concept note: [dsa/concepts/d05_stacks.md](../../dsa/concepts/d05_stacks.md)
- Run: `uv run pytest tests/dsa/d05/test_d05_q01_reverse_with_stack.py --target=questions -v`

### D05.Q02: Balanced bracket sequences

- Level: Intermediate, 20 minutes, priority A
- Prerequisites: D05.L01
- Callables: `is_balanced`
- Question: [dsa/questions/d05_stacks/d05_q02_balanced_brackets.py](../../dsa/questions/d05_stacks/d05_q02_balanced_brackets.py)
- Solution: [dsa/solutions/d05_stacks/d05_q02_balanced_brackets.py](../../dsa/solutions/d05_stacks/d05_q02_balanced_brackets.py)
- Tests: [tests/dsa/d05/test_d05_q02_balanced_brackets.py](../../tests/dsa/d05/test_d05_q02_balanced_brackets.py)
- Concept note: [dsa/concepts/d05_stacks.md](../../dsa/concepts/d05_stacks.md)
- Run: `uv run pytest tests/dsa/d05/test_d05_q02_balanced_brackets.py --target=questions -v`

### D05.Q03: Undo and redo with stacks

- Level: Intermediate, 25 minutes, priority B
- Prerequisites: D05.L01
- Callables: `UndoHistory` (text, type_text, delete, undo, redo)
- Question: [dsa/questions/d05_stacks/d05_q03_undo_history.py](../../dsa/questions/d05_stacks/d05_q03_undo_history.py)
- Solution: [dsa/solutions/d05_stacks/d05_q03_undo_history.py](../../dsa/solutions/d05_stacks/d05_q03_undo_history.py)
- Tests: [tests/dsa/d05/test_d05_q03_undo_history.py](../../tests/dsa/d05/test_d05_q03_undo_history.py)
- Concept note: [dsa/concepts/d05_stacks.md](../../dsa/concepts/d05_stacks.md)
- Run: `uv run pytest tests/dsa/d05/test_d05_q03_undo_history.py --target=questions -v`

## D06

**Queues and deque.** Source PDF pages 139–154. Budget 2 h.

### D06.L01: FIFO queues and a ring buffer

- Level: Intermediate, 50 minutes, priority A
- Prerequisites: D04.L01, D05.L01
- Callables: `ListQueue` (enqueue, dequeue, peek, is_empty), `LinkedQueue` (enqueue, dequeue, peek, is_empty), `DequeQueue` (enqueue, dequeue, peek, is_empty), `RingQueue` (enqueue, dequeue, peek, is_empty, is_full), `front_removal_shifts`
- Question: [dsa/questions/d06_queues/d06_l01_queue_implementations.py](../../dsa/questions/d06_queues/d06_l01_queue_implementations.py)
- Solution: [dsa/solutions/d06_queues/d06_l01_queue_implementations.py](../../dsa/solutions/d06_queues/d06_l01_queue_implementations.py)
- Tests: [tests/dsa/d06/test_d06_l01_queue_implementations.py](../../tests/dsa/d06/test_d06_l01_queue_implementations.py)
- Concept note: [dsa/concepts/d06_queues.md](../../dsa/concepts/d06_queues.md)
- Run: `uv run pytest tests/dsa/d06/test_d06_l01_queue_implementations.py --target=questions -v`

### D06.Q01: A queue built from two stacks

- Level: Intermediate, 20 minutes, priority A
- Prerequisites: D05.L01, D06.L01
- Callables: `TwoStackQueue` (enqueue, dequeue, peek)
- Question: [dsa/questions/d06_queues/d06_q01_queue_from_two_stacks.py](../../dsa/questions/d06_queues/d06_q01_queue_from_two_stacks.py)
- Solution: [dsa/solutions/d06_queues/d06_q01_queue_from_two_stacks.py](../../dsa/solutions/d06_queues/d06_q01_queue_from_two_stacks.py)
- Tests: [tests/dsa/d06/test_d06_q01_queue_from_two_stacks.py](../../tests/dsa/d06/test_d06_q01_queue_from_two_stacks.py)
- Concept note: [dsa/concepts/d06_queues.md](../../dsa/concepts/d06_queues.md)
- Run: `uv run pytest tests/dsa/d06/test_d06_q01_queue_from_two_stacks.py --target=questions -v`

### D06.Q02: Reverse the first k items of a queue

- Level: Intermediate, 25 minutes, priority B
- Prerequisites: D05.L01, D06.L01
- Callables: `reverse_first_k`
- Question: [dsa/questions/d06_queues/d06_q02_reverse_first_k.py](../../dsa/questions/d06_queues/d06_q02_reverse_first_k.py)
- Solution: [dsa/solutions/d06_queues/d06_q02_reverse_first_k.py](../../dsa/solutions/d06_queues/d06_q02_reverse_first_k.py)
- Tests: [tests/dsa/d06/test_d06_q02_reverse_first_k.py](../../tests/dsa/d06/test_d06_q02_reverse_first_k.py)
- Concept note: [dsa/concepts/d06_queues.md](../../dsa/concepts/d06_queues.md)
- Run: `uv run pytest tests/dsa/d06/test_d06_q02_reverse_first_k.py --target=questions -v`

### D06.Q03: Serve a line from both ends in batches

- Level: Intermediate, 25 minutes, priority B
- Prerequisites: D06.L01
- Callables: `service_order`, `last_served`
- Question: [dsa/questions/d06_queues/d06_q03_alternating_batch_service.py](../../dsa/questions/d06_queues/d06_q03_alternating_batch_service.py)
- Solution: [dsa/solutions/d06_queues/d06_q03_alternating_batch_service.py](../../dsa/solutions/d06_queues/d06_q03_alternating_batch_service.py)
- Tests: [tests/dsa/d06/test_d06_q03_alternating_batch_service.py](../../tests/dsa/d06/test_d06_q03_alternating_batch_service.py)
- Concept note: [dsa/concepts/d06_queues.md](../../dsa/concepts/d06_queues.md)
- Run: `uv run pytest tests/dsa/d06/test_d06_q03_alternating_batch_service.py --target=questions -v`

## D07

**Searching.** Source PDF pages 155–163. Budget 1.5 h.

### D07.L01: Linear search

- Level: Beginner, 20 minutes, priority B
- Prerequisites: D02.L01
- Callables: `linear_search`, `linear_search_all`
- Question: [dsa/questions/d07_searching/d07_l01_linear_search.py](../../dsa/questions/d07_searching/d07_l01_linear_search.py)
- Solution: [dsa/solutions/d07_searching/d07_l01_linear_search.py](../../dsa/solutions/d07_searching/d07_l01_linear_search.py)
- Tests: [tests/dsa/d07/test_d07_l01_linear_search.py](../../tests/dsa/d07/test_d07_l01_linear_search.py)
- Concept note: [dsa/concepts/d07_searching.md](../../dsa/concepts/d07_searching.md)
- Run: `uv run pytest tests/dsa/d07/test_d07_l01_linear_search.py --target=questions -v`

### D07.L02: Binary search, iterative and recursive

- Level: Intermediate, 40 minutes, priority A
- Prerequisites: D09.L01
- Callables: `binary_search_iterative`, `binary_search_recursive`, `insertion_point`
- Question: [dsa/questions/d07_searching/d07_l02_binary_search.py](../../dsa/questions/d07_searching/d07_l02_binary_search.py)
- Solution: [dsa/solutions/d07_searching/d07_l02_binary_search.py](../../dsa/solutions/d07_searching/d07_l02_binary_search.py)
- Tests: [tests/dsa/d07/test_d07_l02_binary_search.py](../../tests/dsa/d07/test_d07_l02_binary_search.py)
- Concept note: [dsa/concepts/d07_searching.md](../../dsa/concepts/d07_searching.md)
- Run: `uv run pytest tests/dsa/d07/test_d07_l02_binary_search.py --target=questions -v`

### D07.L03: Exponential search

- Level: Intermediate, 30 minutes, priority B
- Prerequisites: D07.L02
- Callables: `find_range`, `exponential_search`
- Question: [dsa/questions/d07_searching/d07_l03_exponential_search.py](../../dsa/questions/d07_searching/d07_l03_exponential_search.py)
- Solution: [dsa/solutions/d07_searching/d07_l03_exponential_search.py](../../dsa/solutions/d07_searching/d07_l03_exponential_search.py)
- Tests: [tests/dsa/d07/test_d07_l03_exponential_search.py](../../tests/dsa/d07/test_d07_l03_exponential_search.py)
- Concept note: [dsa/concepts/d07_searching.md](../../dsa/concepts/d07_searching.md)
- Run: `uv run pytest tests/dsa/d07/test_d07_l03_exponential_search.py --target=questions -v`

## D08

**Sorting.** Source PDF pages 164–185. Budget 2.5 h.

### D08.L01: Bubble, selection and insertion sort

- Level: Beginner, 45 minutes, priority B
- Prerequisites: D02.L01
- Callables: `bubble_sort`, `selection_sort`, `insertion_sort`
- Question: [dsa/questions/d08_sorting/d08_l01_elementary_sorts.py](../../dsa/questions/d08_sorting/d08_l01_elementary_sorts.py)
- Solution: [dsa/solutions/d08_sorting/d08_l01_elementary_sorts.py](../../dsa/solutions/d08_sorting/d08_l01_elementary_sorts.py)
- Tests: [tests/dsa/d08/test_d08_l01_elementary_sorts.py](../../tests/dsa/d08/test_d08_l01_elementary_sorts.py)
- Concept note: [dsa/concepts/d08_sorting.md](../../dsa/concepts/d08_sorting.md)
- Run: `uv run pytest tests/dsa/d08/test_d08_l01_elementary_sorts.py --target=questions -v`

### D08.L02: Merge sort and quicksort

- Level: Intermediate, 75 minutes, priority A
- Prerequisites: D09.L01
- Callables: `merge`, `merge_sort`, `partition`, `quick_sort`
- Question: [dsa/questions/d08_sorting/d08_l02_merge_and_quick_sort.py](../../dsa/questions/d08_sorting/d08_l02_merge_and_quick_sort.py)
- Solution: [dsa/solutions/d08_sorting/d08_l02_merge_and_quick_sort.py](../../dsa/solutions/d08_sorting/d08_l02_merge_and_quick_sort.py)
- Tests: [tests/dsa/d08/test_d08_l02_merge_and_quick_sort.py](../../tests/dsa/d08/test_d08_l02_merge_and_quick_sort.py)
- Concept note: [dsa/concepts/d08_sorting.md](../../dsa/concepts/d08_sorting.md)
- Run: `uv run pytest tests/dsa/d08/test_d08_l02_merge_and_quick_sort.py --target=questions -v`

### D08.L03: Counting sort for a bounded integer domain

- Level: Intermediate, 30 minutes, priority B
- Prerequisites: D08.L01
- Callables: `counting_sort`, `counting_sort_records`
- Question: [dsa/questions/d08_sorting/d08_l03_counting_sort.py](../../dsa/questions/d08_sorting/d08_l03_counting_sort.py)
- Solution: [dsa/solutions/d08_sorting/d08_l03_counting_sort.py](../../dsa/solutions/d08_sorting/d08_l03_counting_sort.py)
- Tests: [tests/dsa/d08/test_d08_l03_counting_sort.py](../../tests/dsa/d08/test_d08_l03_counting_sort.py)
- Concept note: [dsa/concepts/d08_sorting.md](../../dsa/concepts/d08_sorting.md)
- Run: `uv run pytest tests/dsa/d08/test_d08_l03_counting_sort.py --target=questions -v`

## D09

**Recursion.** Source PDF pages 186–197. Budget 1.5 h.

### D09.L01: Base case, recursive case and the call stack

- Level: Beginner, 30 minutes, priority A
- Prerequisites: D01.L01
- Callables: `recursive_sum`, `iterative_sum`, `call_trace`, `nesting_depth`, `flatten`, `flatten_iterative`
- Question: [dsa/questions/d09_recursion/d09_l01_recursion_basics.py](../../dsa/questions/d09_recursion/d09_l01_recursion_basics.py)
- Solution: [dsa/solutions/d09_recursion/d09_l01_recursion_basics.py](../../dsa/solutions/d09_recursion/d09_l01_recursion_basics.py)
- Tests: [tests/dsa/d09/test_d09_l01_recursion_basics.py](../../tests/dsa/d09/test_d09_l01_recursion_basics.py)
- Concept note: [dsa/concepts/d09_recursion.md](../../dsa/concepts/d09_recursion.md)
- Run: `uv run pytest tests/dsa/d09/test_d09_l01_recursion_basics.py --target=questions -v`

### D09.Q01: Numbers from n down to 1

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D09.L01
- Callables: `descending_sequence`, `print_descending`
- Question: [dsa/questions/d09_recursion/d09_q01_descending_sequence.py](../../dsa/questions/d09_recursion/d09_q01_descending_sequence.py)
- Solution: [dsa/solutions/d09_recursion/d09_q01_descending_sequence.py](../../dsa/solutions/d09_recursion/d09_q01_descending_sequence.py)
- Tests: [tests/dsa/d09/test_d09_q01_descending_sequence.py](../../tests/dsa/d09/test_d09_q01_descending_sequence.py)
- Concept note: [dsa/concepts/d09_recursion.md](../../dsa/concepts/d09_recursion.md)
- Run: `uv run pytest tests/dsa/d09/test_d09_q01_descending_sequence.py --target=questions -v`

### D09.Q02: Sum of the first n positive integers

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D09.L01
- Callables: `sum_recursive`, `sum_iterative`, `sum_formula`
- Question: [dsa/questions/d09_recursion/d09_q02_sum_first_n.py](../../dsa/questions/d09_recursion/d09_q02_sum_first_n.py)
- Solution: [dsa/solutions/d09_recursion/d09_q02_sum_first_n.py](../../dsa/solutions/d09_recursion/d09_q02_sum_first_n.py)
- Tests: [tests/dsa/d09/test_d09_q02_sum_first_n.py](../../tests/dsa/d09/test_d09_q02_sum_first_n.py)
- Concept note: [dsa/concepts/d09_recursion.md](../../dsa/concepts/d09_recursion.md)
- Run: `uv run pytest tests/dsa/d09/test_d09_q02_sum_first_n.py --target=questions -v`

### D09.Q03: Count the digits of an integer

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D09.L01
- Callables: `count_digits`
- Question: [dsa/questions/d09_recursion/d09_q03_count_digits.py](../../dsa/questions/d09_recursion/d09_q03_count_digits.py)
- Solution: [dsa/solutions/d09_recursion/d09_q03_count_digits.py](../../dsa/solutions/d09_recursion/d09_q03_count_digits.py)
- Tests: [tests/dsa/d09/test_d09_q03_count_digits.py](../../tests/dsa/d09/test_d09_q03_count_digits.py)
- Concept note: [dsa/concepts/d09_recursion.md](../../dsa/concepts/d09_recursion.md)
- Run: `uv run pytest tests/dsa/d09/test_d09_q03_count_digits.py --target=questions -v`

### D09.Q04: Recursive exponentiation and squaring

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D09.L01
- Callables: `power`, `fast_power`
- Question: [dsa/questions/d09_recursion/d09_q04_power.py](../../dsa/questions/d09_recursion/d09_q04_power.py)
- Solution: [dsa/solutions/d09_recursion/d09_q04_power.py](../../dsa/solutions/d09_recursion/d09_q04_power.py)
- Tests: [tests/dsa/d09/test_d09_q04_power.py](../../tests/dsa/d09/test_d09_q04_power.py)
- Concept note: [dsa/concepts/d09_recursion.md](../../dsa/concepts/d09_recursion.md)
- Run: `uv run pytest tests/dsa/d09/test_d09_q04_power.py --target=questions -v`

## D10

**Hashing.** Source PDF pages 198–213. Budget 1.5 h.

### D10.L01: Hash tables with chaining and open addressing

- Level: Intermediate, 45 minutes, priority B
- Prerequisites: D02.L01, P01.05
- Callables: `bucket_index`, `ChainedHashTable` (load_factor, put, get, remove), `OpenAddressingHashTable` (put, get, remove)
- Question: [dsa/questions/d10_hashing/d10_l01_hash_tables.py](../../dsa/questions/d10_hashing/d10_l01_hash_tables.py)
- Solution: [dsa/solutions/d10_hashing/d10_l01_hash_tables.py](../../dsa/solutions/d10_hashing/d10_l01_hash_tables.py)
- Tests: [tests/dsa/d10/test_d10_l01_hash_tables.py](../../tests/dsa/d10/test_d10_l01_hash_tables.py)
- Concept note: [dsa/concepts/d10_hashing.md](../../dsa/concepts/d10_hashing.md)
- Run: `uv run pytest tests/dsa/d10/test_d10_l01_hash_tables.py --target=questions -v`

### D10.L02: dict, set, Counter and defaultdict in practice

- Level: Beginner, 30 minutes, priority A
- Prerequisites: P01.04, P01.05
- Callables: `count_words`, `group_by_length`, `common_items`, `keep_first`, `is_hashable`, `cached`
- Question: [dsa/questions/d10_hashing/d10_l02_dict_and_set_operations.py](../../dsa/questions/d10_hashing/d10_l02_dict_and_set_operations.py)
- Solution: [dsa/solutions/d10_hashing/d10_l02_dict_and_set_operations.py](../../dsa/solutions/d10_hashing/d10_l02_dict_and_set_operations.py)
- Tests: [tests/dsa/d10/test_d10_l02_dict_and_set_operations.py](../../tests/dsa/d10/test_d10_l02_dict_and_set_operations.py)
- Concept note: [dsa/concepts/d10_hashing.md](../../dsa/concepts/d10_hashing.md)
- Run: `uv run pytest tests/dsa/d10/test_d10_l02_dict_and_set_operations.py --target=questions -v`

### D10.Q01: First non-repeating character

- Level: Beginner, 15 minutes, priority A
- Prerequisites: D10.L02
- Callables: `first_non_repeating`
- Question: [dsa/questions/d10_hashing/d10_q01_first_non_repeating_character.py](../../dsa/questions/d10_hashing/d10_q01_first_non_repeating_character.py)
- Solution: [dsa/solutions/d10_hashing/d10_q01_first_non_repeating_character.py](../../dsa/solutions/d10_hashing/d10_q01_first_non_repeating_character.py)
- Tests: [tests/dsa/d10/test_d10_q01_first_non_repeating_character.py](../../tests/dsa/d10/test_d10_q01_first_non_repeating_character.py)
- Concept note: [dsa/concepts/d10_hashing.md](../../dsa/concepts/d10_hashing.md)
- Run: `uv run pytest tests/dsa/d10/test_d10_q01_first_non_repeating_character.py --target=questions -v`

## D11

**Problem-solving patterns.** Source PDF pages 214–244. Budget 6.5 h.

### D11.Q01: Largest sum of a fixed-size window

- Level: Beginner, 15 minutes, priority A
- Prerequisites: D02.L01
- Callables: `max_window_sum`
- Question: [dsa/questions/d11_patterns/d11_q01_fixed_window_sum.py](../../dsa/questions/d11_patterns/d11_q01_fixed_window_sum.py)
- Solution: [dsa/solutions/d11_patterns/d11_q01_fixed_window_sum.py](../../dsa/solutions/d11_patterns/d11_q01_fixed_window_sum.py)
- Tests: [tests/dsa/d11/test_d11_q01_fixed_window_sum.py](../../tests/dsa/d11/test_d11_q01_fixed_window_sum.py)
- Concept note: [dsa/concepts/d11_sliding_window.md](../../dsa/concepts/d11_sliding_window.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q01_fixed_window_sum.py --target=questions -v`

### D11.Q02: Start positions of anagram windows

- Level: Intermediate, 30 minutes, priority B
- Prerequisites: D11.Q01, D10.L02
- Callables: `find_anagram_windows`
- Question: [dsa/questions/d11_patterns/d11_q02_anagram_windows.py](../../dsa/questions/d11_patterns/d11_q02_anagram_windows.py)
- Solution: [dsa/solutions/d11_patterns/d11_q02_anagram_windows.py](../../dsa/solutions/d11_patterns/d11_q02_anagram_windows.py)
- Tests: [tests/dsa/d11/test_d11_q02_anagram_windows.py](../../tests/dsa/d11/test_d11_q02_anagram_windows.py)
- Concept note: [dsa/concepts/d11_sliding_window.md](../../dsa/concepts/d11_sliding_window.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q02_anagram_windows.py --target=questions -v`

### D11.Q03: Remove duplicates from sorted data in place

- Level: Beginner, 15 minutes, priority A
- Prerequisites: D02.Q03
- Variant of C05
- Callables: `dedupe_sorted`
- Question: [dsa/questions/d11_patterns/d11_q03_dedupe_sorted.py](../../dsa/questions/d11_patterns/d11_q03_dedupe_sorted.py)
- Solution: [dsa/solutions/d11_patterns/d11_q03_dedupe_sorted.py](../../dsa/solutions/d11_patterns/d11_q03_dedupe_sorted.py)
- Tests: [tests/dsa/d11/test_d11_q03_dedupe_sorted.py](../../tests/dsa/d11/test_d11_q03_dedupe_sorted.py)
- Concept note: [dsa/concepts/d11_two_pointers.md](../../dsa/concepts/d11_two_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q03_dedupe_sorted.py --target=questions -v`

### D11.Q04: All unique triplets that sum to zero

- Level: Advanced, 30 minutes, priority B
- Prerequisites: D11.Q05, D08.L01
- Callables: `zero_sum_triplets`
- Question: [dsa/questions/d11_patterns/d11_q04_zero_sum_triplets.py](../../dsa/questions/d11_patterns/d11_q04_zero_sum_triplets.py)
- Solution: [dsa/solutions/d11_patterns/d11_q04_zero_sum_triplets.py](../../dsa/solutions/d11_patterns/d11_q04_zero_sum_triplets.py)
- Tests: [tests/dsa/d11/test_d11_q04_zero_sum_triplets.py](../../tests/dsa/d11/test_d11_q04_zero_sum_triplets.py)
- Concept note: [dsa/concepts/d11_two_pointers.md](../../dsa/concepts/d11_two_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q04_zero_sum_triplets.py --target=questions -v`

### D11.Q05: Two Sum on sorted input

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D02.Q03
- Variant of C14
- Callables: `two_sum_sorted`
- Question: [dsa/questions/d11_patterns/d11_q05_two_sum_sorted.py](../../dsa/questions/d11_patterns/d11_q05_two_sum_sorted.py)
- Solution: [dsa/solutions/d11_patterns/d11_q05_two_sum_sorted.py](../../dsa/solutions/d11_patterns/d11_q05_two_sum_sorted.py)
- Tests: [tests/dsa/d11/test_d11_q05_two_sum_sorted.py](../../tests/dsa/d11/test_d11_q05_two_sum_sorted.py)
- Concept note: [dsa/concepts/d11_two_pointers.md](../../dsa/concepts/d11_two_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q05_two_sum_sorted.py --target=questions -v`

### D11.Q06: Detect a cycle in a linked list

- Level: Intermediate, 15 minutes, priority A
- Prerequisites: D04.Q01
- Callables: `has_cycle`
- Question: [dsa/questions/d11_patterns/d11_q06_detect_cycle.py](../../dsa/questions/d11_patterns/d11_q06_detect_cycle.py)
- Solution: [dsa/solutions/d11_patterns/d11_q06_detect_cycle.py](../../dsa/solutions/d11_patterns/d11_q06_detect_cycle.py)
- Tests: [tests/dsa/d11/test_d11_q06_detect_cycle.py](../../tests/dsa/d11/test_d11_q06_detect_cycle.py)
- Concept note: [dsa/concepts/d11_fast_slow_pointers.md](../../dsa/concepts/d11_fast_slow_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q06_detect_cycle.py --target=questions -v`

### D11.Q07: Find the node where a cycle begins

- Level: Intermediate, 20 minutes, priority B
- Prerequisites: D11.Q06
- Callables: `cycle_entry`
- Question: [dsa/questions/d11_patterns/d11_q07_cycle_entry.py](../../dsa/questions/d11_patterns/d11_q07_cycle_entry.py)
- Solution: [dsa/solutions/d11_patterns/d11_q07_cycle_entry.py](../../dsa/solutions/d11_patterns/d11_q07_cycle_entry.py)
- Tests: [tests/dsa/d11/test_d11_q07_cycle_entry.py](../../tests/dsa/d11/test_d11_q07_cycle_entry.py)
- Concept note: [dsa/concepts/d11_fast_slow_pointers.md](../../dsa/concepts/d11_fast_slow_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q07_cycle_entry.py --target=questions -v`

### D11.Q08: Find the repeated number without extra space

- Level: Advanced, 20 minutes, priority B
- Prerequisites: D11.Q07
- Variant of C07
- Callables: `find_repeated_number`
- Question: [dsa/questions/d11_patterns/d11_q08_find_repeated_number.py](../../dsa/questions/d11_patterns/d11_q08_find_repeated_number.py)
- Solution: [dsa/solutions/d11_patterns/d11_q08_find_repeated_number.py](../../dsa/solutions/d11_patterns/d11_q08_find_repeated_number.py)
- Tests: [tests/dsa/d11/test_d11_q08_find_repeated_number.py](../../tests/dsa/d11/test_d11_q08_find_repeated_number.py)
- Concept note: [dsa/concepts/d11_fast_slow_pointers.md](../../dsa/concepts/d11_fast_slow_pointers.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q08_find_repeated_number.py --target=questions -v`

### D11.Q09: Count subarrays with a target sum

- Level: Intermediate, 20 minutes, priority A
- Prerequisites: D10.L02
- Callables: `count_subarrays_with_sum`
- Question: [dsa/questions/d11_patterns/d11_q09_subarrays_with_sum.py](../../dsa/questions/d11_patterns/d11_q09_subarrays_with_sum.py)
- Solution: [dsa/solutions/d11_patterns/d11_q09_subarrays_with_sum.py](../../dsa/solutions/d11_patterns/d11_q09_subarrays_with_sum.py)
- Tests: [tests/dsa/d11/test_d11_q09_subarrays_with_sum.py](../../tests/dsa/d11/test_d11_q09_subarrays_with_sum.py)
- Concept note: [dsa/concepts/d11_prefix_sums.md](../../dsa/concepts/d11_prefix_sums.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q09_subarrays_with_sum.py --target=questions -v`

### D11.Q10: Longest subarray with equal zeros and ones

- Level: Intermediate, 20 minutes, priority B
- Prerequisites: D11.Q09
- Callables: `longest_balanced_binary`
- Question: [dsa/questions/d11_patterns/d11_q10_longest_balanced_binary.py](../../dsa/questions/d11_patterns/d11_q10_longest_balanced_binary.py)
- Solution: [dsa/solutions/d11_patterns/d11_q10_longest_balanced_binary.py](../../dsa/solutions/d11_patterns/d11_q10_longest_balanced_binary.py)
- Tests: [tests/dsa/d11/test_d11_q10_longest_balanced_binary.py](../../tests/dsa/d11/test_d11_q10_longest_balanced_binary.py)
- Concept note: [dsa/concepts/d11_prefix_sums.md](../../dsa/concepts/d11_prefix_sums.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q10_longest_balanced_binary.py --target=questions -v`

### D11.Q11: Count subarrays with a sum divisible by k

- Level: Intermediate, 25 minutes, priority B
- Prerequisites: D11.Q09
- Callables: `count_divisible_subarrays`
- Question: [dsa/questions/d11_patterns/d11_q11_divisible_subarrays.py](../../dsa/questions/d11_patterns/d11_q11_divisible_subarrays.py)
- Solution: [dsa/solutions/d11_patterns/d11_q11_divisible_subarrays.py](../../dsa/solutions/d11_patterns/d11_q11_divisible_subarrays.py)
- Tests: [tests/dsa/d11/test_d11_q11_divisible_subarrays.py](../../tests/dsa/d11/test_d11_q11_divisible_subarrays.py)
- Concept note: [dsa/concepts/d11_prefix_sums.md](../../dsa/concepts/d11_prefix_sums.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q11_divisible_subarrays.py --target=questions -v`

### D11.Q12: The k most frequent items

- Level: Intermediate, 20 minutes, priority B
- Prerequisites: D10.L02
- Callables: `top_k_frequent`
- Question: [dsa/questions/d11_patterns/d11_q12_top_k_frequent.py](../../dsa/questions/d11_patterns/d11_q12_top_k_frequent.py)
- Solution: [dsa/solutions/d11_patterns/d11_q12_top_k_frequent.py](../../dsa/solutions/d11_patterns/d11_q12_top_k_frequent.py)
- Tests: [tests/dsa/d11/test_d11_q12_top_k_frequent.py](../../tests/dsa/d11/test_d11_q12_top_k_frequent.py)
- Concept note: [dsa/concepts/d11_hashing.md](../../dsa/concepts/d11_hashing.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q12_top_k_frequent.py --target=questions -v`

### D11.Q13: Isomorphic strings

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D10.L02
- Callables: `is_isomorphic`
- Question: [dsa/questions/d11_patterns/d11_q13_isomorphic_strings.py](../../dsa/questions/d11_patterns/d11_q13_isomorphic_strings.py)
- Solution: [dsa/solutions/d11_patterns/d11_q13_isomorphic_strings.py](../../dsa/solutions/d11_patterns/d11_q13_isomorphic_strings.py)
- Tests: [tests/dsa/d11/test_d11_q13_isomorphic_strings.py](../../tests/dsa/d11/test_d11_q13_isomorphic_strings.py)
- Concept note: [dsa/concepts/d11_hashing.md](../../dsa/concepts/d11_hashing.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q13_isomorphic_strings.py --target=questions -v`

### D11.Q14: First and last position of a value

- Level: Intermediate, 20 minutes, priority A
- Prerequisites: D07.L02
- Callables: `search_range`
- Question: [dsa/questions/d11_patterns/d11_q14_first_and_last_position.py](../../dsa/questions/d11_patterns/d11_q14_first_and_last_position.py)
- Solution: [dsa/solutions/d11_patterns/d11_q14_first_and_last_position.py](../../dsa/solutions/d11_patterns/d11_q14_first_and_last_position.py)
- Tests: [tests/dsa/d11/test_d11_q14_first_and_last_position.py](../../tests/dsa/d11/test_d11_q14_first_and_last_position.py)
- Concept note: [dsa/concepts/d11_binary_search_patterns.md](../../dsa/concepts/d11_binary_search_patterns.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q14_first_and_last_position.py --target=questions -v`

### D11.Q15: Earliest day to form adjacent groups

- Level: Advanced, 25 minutes, priority C
- Prerequisites: D11.Q14
- Callables: `earliest_group_day`
- Question: [dsa/questions/d11_patterns/d11_q15_earliest_group_day.py](../../dsa/questions/d11_patterns/d11_q15_earliest_group_day.py)
- Solution: [dsa/solutions/d11_patterns/d11_q15_earliest_group_day.py](../../dsa/solutions/d11_patterns/d11_q15_earliest_group_day.py)
- Tests: [tests/dsa/d11/test_d11_q15_earliest_group_day.py](../../tests/dsa/d11/test_d11_q15_earliest_group_day.py)
- Concept note: [dsa/concepts/d11_binary_search_patterns.md](../../dsa/concepts/d11_binary_search_patterns.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q15_earliest_group_day.py --target=questions -v`

### D11.Q16: Maximise the minimum distance between placements

- Level: Advanced, 25 minutes, priority C
- Prerequisites: D11.Q15
- Callables: `max_min_distance`
- Question: [dsa/questions/d11_patterns/d11_q16_max_min_distance.py](../../dsa/questions/d11_patterns/d11_q16_max_min_distance.py)
- Solution: [dsa/solutions/d11_patterns/d11_q16_max_min_distance.py](../../dsa/solutions/d11_patterns/d11_q16_max_min_distance.py)
- Tests: [tests/dsa/d11/test_d11_q16_max_min_distance.py](../../tests/dsa/d11/test_d11_q16_max_min_distance.py)
- Concept note: [dsa/concepts/d11_binary_search_patterns.md](../../dsa/concepts/d11_binary_search_patterns.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q16_max_min_distance.py --target=questions -v`

### D11.Q17: Most non-overlapping intervals

- Level: Intermediate, 20 minutes, priority B
- Prerequisites: D08.L01
- Callables: `select_intervals`
- Question: [dsa/questions/d11_patterns/d11_q17_interval_selection.py](../../dsa/questions/d11_patterns/d11_q17_interval_selection.py)
- Solution: [dsa/solutions/d11_patterns/d11_q17_interval_selection.py](../../dsa/solutions/d11_patterns/d11_q17_interval_selection.py)
- Tests: [tests/dsa/d11/test_d11_q17_interval_selection.py](../../tests/dsa/d11/test_d11_q17_interval_selection.py)
- Concept note: [dsa/concepts/d11_greedy.md](../../dsa/concepts/d11_greedy.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q17_interval_selection.py --target=questions -v`

### D11.Q18: Fewest platforms for a timetable

- Level: Intermediate, 25 minutes, priority B
- Prerequisites: D11.Q17
- Callables: `min_platforms`
- Question: [dsa/questions/d11_patterns/d11_q18_minimum_platforms.py](../../dsa/questions/d11_patterns/d11_q18_minimum_platforms.py)
- Solution: [dsa/solutions/d11_patterns/d11_q18_minimum_platforms.py](../../dsa/solutions/d11_patterns/d11_q18_minimum_platforms.py)
- Tests: [tests/dsa/d11/test_d11_q18_minimum_platforms.py](../../tests/dsa/d11/test_d11_q18_minimum_platforms.py)
- Concept note: [dsa/concepts/d11_greedy.md](../../dsa/concepts/d11_greedy.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q18_minimum_platforms.py --target=questions -v`

### D11.Q19: Can the last position be reached?

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D02.L01
- Callables: `can_reach_end`
- Question: [dsa/questions/d11_patterns/d11_q19_can_reach_end.py](../../dsa/questions/d11_patterns/d11_q19_can_reach_end.py)
- Solution: [dsa/solutions/d11_patterns/d11_q19_can_reach_end.py](../../dsa/solutions/d11_patterns/d11_q19_can_reach_end.py)
- Tests: [tests/dsa/d11/test_d11_q19_can_reach_end.py](../../tests/dsa/d11/test_d11_q19_can_reach_end.py)
- Concept note: [dsa/concepts/d11_greedy.md](../../dsa/concepts/d11_greedy.md)
- Run: `uv run pytest tests/dsa/d11/test_d11_q19_can_reach_end.py --target=questions -v`

## D12

**Trees.** Source PDF pages 245–287. Budget 5 h.

### D12.L01: Tree terminology and traversals

- Level: Beginner, 45 minutes, priority A
- Prerequisites: D09.L01, D06.L01
- Callables: `preorder`, `inorder`, `postorder`, `inorder_iterative`, `level_order`, `height`, `depth_of`, `degree`
- Question: [dsa/questions/d12_trees/d12_l01_tree_traversals.py](../../dsa/questions/d12_trees/d12_l01_tree_traversals.py)
- Solution: [dsa/solutions/d12_trees/d12_l01_tree_traversals.py](../../dsa/solutions/d12_trees/d12_l01_tree_traversals.py)
- Tests: [tests/dsa/d12/test_d12_l01_tree_traversals.py](../../tests/dsa/d12/test_d12_l01_tree_traversals.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_l01_tree_traversals.py --target=questions -v`

### D12.L02: Binary search tree insert, search and delete

- Level: Intermediate, 60 minutes, priority A
- Prerequisites: D12.L01
- Callables: `BinarySearchTree` (contains, insert, delete, inorder)
- Question: [dsa/questions/d12_trees/d12_l02_binary_search_tree.py](../../dsa/questions/d12_trees/d12_l02_binary_search_tree.py)
- Solution: [dsa/solutions/d12_trees/d12_l02_binary_search_tree.py](../../dsa/solutions/d12_trees/d12_l02_binary_search_tree.py)
- Tests: [tests/dsa/d12/test_d12_l02_binary_search_tree.py](../../tests/dsa/d12/test_d12_l02_binary_search_tree.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_l02_binary_search_tree.py --target=questions -v`

### D12.L03: N-ary tree with depth-first and breadth-first traversal

- Level: Beginner, 20 minutes, priority B
- Prerequisites: D12.L01
- Callables: `add_child`, `dfs_values`, `bfs_values`, `leaf_values`
- Question: [dsa/questions/d12_trees/d12_l03_nary_tree.py](../../dsa/questions/d12_trees/d12_l03_nary_tree.py)
- Solution: [dsa/solutions/d12_trees/d12_l03_nary_tree.py](../../dsa/solutions/d12_trees/d12_l03_nary_tree.py)
- Tests: [tests/dsa/d12/test_d12_l03_nary_tree.py](../../tests/dsa/d12/test_d12_l03_nary_tree.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_l03_nary_tree.py --target=questions -v`

### D12.L04: Aggregating subtree state in postorder

- Level: Advanced, 25 minutes, priority C
- Prerequisites: D12.L01
- Callables: `subtree_sizes`, `max_non_adjacent_sum`, `diameter`
- Question: [dsa/questions/d12_trees/d12_l04_tree_dp.py](../../dsa/questions/d12_trees/d12_l04_tree_dp.py)
- Solution: [dsa/solutions/d12_trees/d12_l04_tree_dp.py](../../dsa/solutions/d12_trees/d12_l04_tree_dp.py)
- Tests: [tests/dsa/d12/test_d12_l04_tree_dp.py](../../tests/dsa/d12/test_d12_l04_tree_dp.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_l04_tree_dp.py --target=questions -v`

### D12.Q01: Maximum depth of a binary tree

- Level: Beginner, 10 minutes, priority A
- Prerequisites: D12.L01
- Callables: `max_depth`
- Question: [dsa/questions/d12_trees/d12_q01_max_depth.py](../../dsa/questions/d12_trees/d12_q01_max_depth.py)
- Solution: [dsa/solutions/d12_trees/d12_q01_max_depth.py](../../dsa/solutions/d12_trees/d12_q01_max_depth.py)
- Tests: [tests/dsa/d12/test_d12_q01_max_depth.py](../../tests/dsa/d12/test_d12_q01_max_depth.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q01_max_depth.py --target=questions -v`

### D12.Q02: Count the nodes of a binary tree

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D12.L01
- Callables: `count_nodes`
- Question: [dsa/questions/d12_trees/d12_q02_count_nodes.py](../../dsa/questions/d12_trees/d12_q02_count_nodes.py)
- Solution: [dsa/solutions/d12_trees/d12_q02_count_nodes.py](../../dsa/solutions/d12_trees/d12_q02_count_nodes.py)
- Tests: [tests/dsa/d12/test_d12_q02_count_nodes.py](../../tests/dsa/d12/test_d12_q02_count_nodes.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q02_count_nodes.py --target=questions -v`

### D12.Q03: Sum of all values in a binary tree

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D12.L01
- Callables: `sum_values`
- Question: [dsa/questions/d12_trees/d12_q03_sum_values.py](../../dsa/questions/d12_trees/d12_q03_sum_values.py)
- Solution: [dsa/solutions/d12_trees/d12_q03_sum_values.py](../../dsa/solutions/d12_trees/d12_q03_sum_values.py)
- Tests: [tests/dsa/d12/test_d12_q03_sum_values.py](../../tests/dsa/d12/test_d12_q03_sum_values.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q03_sum_values.py --target=questions -v`

### D12.Q04: Is this a binary search tree?

- Level: Intermediate, 20 minutes, priority A
- Prerequisites: D12.L02
- Callables: `is_valid_bst`
- Question: [dsa/questions/d12_trees/d12_q04_validate_bst.py](../../dsa/questions/d12_trees/d12_q04_validate_bst.py)
- Solution: [dsa/solutions/d12_trees/d12_q04_validate_bst.py](../../dsa/solutions/d12_trees/d12_q04_validate_bst.py)
- Tests: [tests/dsa/d12/test_d12_q04_validate_bst.py](../../tests/dsa/d12/test_d12_q04_validate_bst.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q04_validate_bst.py --target=questions -v`

### D12.Q05: Lowest common ancestor in a binary search tree

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D12.L02
- Callables: `lowest_common_ancestor`
- Question: [dsa/questions/d12_trees/d12_q05_lowest_common_ancestor.py](../../dsa/questions/d12_trees/d12_q05_lowest_common_ancestor.py)
- Solution: [dsa/solutions/d12_trees/d12_q05_lowest_common_ancestor.py](../../dsa/solutions/d12_trees/d12_q05_lowest_common_ancestor.py)
- Tests: [tests/dsa/d12/test_d12_q05_lowest_common_ancestor.py](../../tests/dsa/d12/test_d12_q05_lowest_common_ancestor.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q05_lowest_common_ancestor.py --target=questions -v`

### D12.Q06: Kth smallest value in a binary search tree

- Level: Intermediate, 20 minutes, priority B
- Prerequisites: D12.L02
- Callables: `kth_smallest`
- Question: [dsa/questions/d12_trees/d12_q06_kth_smallest.py](../../dsa/questions/d12_trees/d12_q06_kth_smallest.py)
- Solution: [dsa/solutions/d12_trees/d12_q06_kth_smallest.py](../../dsa/solutions/d12_trees/d12_q06_kth_smallest.py)
- Tests: [tests/dsa/d12/test_d12_q06_kth_smallest.py](../../tests/dsa/d12/test_d12_q06_kth_smallest.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q06_kth_smallest.py --target=questions -v`

### D12.Q07: Largest value in an N-ary tree

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D12.L03
- Callables: `nary_max`
- Question: [dsa/questions/d12_trees/d12_q07_nary_maximum.py](../../dsa/questions/d12_trees/d12_q07_nary_maximum.py)
- Solution: [dsa/solutions/d12_trees/d12_q07_nary_maximum.py](../../dsa/solutions/d12_trees/d12_q07_nary_maximum.py)
- Tests: [tests/dsa/d12/test_d12_q07_nary_maximum.py](../../tests/dsa/d12/test_d12_q07_nary_maximum.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q07_nary_maximum.py --target=questions -v`

### D12.Q08: Height of an N-ary tree

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D12.L03
- Callables: `nary_height`
- Question: [dsa/questions/d12_trees/d12_q08_nary_height.py](../../dsa/questions/d12_trees/d12_q08_nary_height.py)
- Solution: [dsa/solutions/d12_trees/d12_q08_nary_height.py](../../dsa/solutions/d12_trees/d12_q08_nary_height.py)
- Tests: [tests/dsa/d12/test_d12_q08_nary_height.py](../../tests/dsa/d12/test_d12_q08_nary_height.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q08_nary_height.py --target=questions -v`

### D12.Q09: Maximum path sum in a binary tree

- Level: Advanced, 30 minutes, priority C
- Prerequisites: D12.L04
- Callables: `max_path_sum`
- Question: [dsa/questions/d12_trees/d12_q09_max_path_sum.py](../../dsa/questions/d12_trees/d12_q09_max_path_sum.py)
- Solution: [dsa/solutions/d12_trees/d12_q09_max_path_sum.py](../../dsa/solutions/d12_trees/d12_q09_max_path_sum.py)
- Tests: [tests/dsa/d12/test_d12_q09_max_path_sum.py](../../tests/dsa/d12/test_d12_q09_max_path_sum.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q09_max_path_sum.py --target=questions -v`

### D12.Q10: Sum of the left leaves

- Level: Beginner, 15 minutes, priority B
- Prerequisites: D12.L01
- Callables: `sum_left_leaves`
- Question: [dsa/questions/d12_trees/d12_q10_sum_left_leaves.py](../../dsa/questions/d12_trees/d12_q10_sum_left_leaves.py)
- Solution: [dsa/solutions/d12_trees/d12_q10_sum_left_leaves.py](../../dsa/solutions/d12_trees/d12_q10_sum_left_leaves.py)
- Tests: [tests/dsa/d12/test_d12_q10_sum_left_leaves.py](../../tests/dsa/d12/test_d12_q10_sum_left_leaves.py)
- Concept note: [dsa/concepts/d12_trees.md](../../dsa/concepts/d12_trees.md)
- Run: `uv run pytest tests/dsa/d12/test_d12_q10_sum_left_leaves.py --target=questions -v`

## D13

**Graphs.** Source PDF pages 288–364. Budget 10 h.

### D13.L01: Adjacency lists, matrices and degrees

- Level: Beginner, 30 minutes, priority A
- Prerequisites: D10.L02
- Callables: `build_adjacency`, `build_weighted_adjacency`, `build_matrix`, `degrees`, `in_out_degrees`
- Question: [dsa/questions/d13_graphs/d13_l01_graph_representations.py](../../dsa/questions/d13_graphs/d13_l01_graph_representations.py)
- Solution: [dsa/solutions/d13_graphs/d13_l01_graph_representations.py](../../dsa/solutions/d13_graphs/d13_l01_graph_representations.py)
- Tests: [tests/dsa/d13/test_d13_l01_graph_representations.py](../../tests/dsa/d13/test_d13_l01_graph_representations.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l01_graph_representations.py --target=questions -v`

### D13.L02: Depth-first and breadth-first search

- Level: Intermediate, 45 minutes, priority A
- Prerequisites: D13.L01, D09.L01, D06.L01
- Callables: `dfs_recursive`, `dfs_iterative`, `bfs_order`, `bfs_distances`, `connected_components`
- Question: [dsa/questions/d13_graphs/d13_l02_dfs_and_bfs.py](../../dsa/questions/d13_graphs/d13_l02_dfs_and_bfs.py)
- Solution: [dsa/solutions/d13_graphs/d13_l02_dfs_and_bfs.py](../../dsa/solutions/d13_graphs/d13_l02_dfs_and_bfs.py)
- Tests: [tests/dsa/d13/test_d13_l02_dfs_and_bfs.py](../../tests/dsa/d13/test_d13_l02_dfs_and_bfs.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l02_dfs_and_bfs.py --target=questions -v`

### D13.L03: Multi-source BFS and 0-1 BFS

- Level: Intermediate, 40 minutes, priority B
- Prerequisites: D13.L02
- Callables: `multi_source_distances`, `zero_one_bfs`
- Question: [dsa/questions/d13_graphs/d13_l03_multi_source_and_zero_one_bfs.py](../../dsa/questions/d13_graphs/d13_l03_multi_source_and_zero_one_bfs.py)
- Solution: [dsa/solutions/d13_graphs/d13_l03_multi_source_and_zero_one_bfs.py](../../dsa/solutions/d13_graphs/d13_l03_multi_source_and_zero_one_bfs.py)
- Tests: [tests/dsa/d13/test_d13_l03_multi_source_and_zero_one_bfs.py](../../tests/dsa/d13/test_d13_l03_multi_source_and_zero_one_bfs.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l03_multi_source_and_zero_one_bfs.py --target=questions -v`

### D13.L04: Dijkstra, Bellman-Ford and Floyd-Warshall

- Level: Advanced, 75 minutes, priority B
- Prerequisites: D13.L02, D13.L03
- Callables: `dijkstra`, `bellman_ford`, `floyd_warshall`
- Question: [dsa/questions/d13_graphs/d13_l04_shortest_paths.py](../../dsa/questions/d13_graphs/d13_l04_shortest_paths.py)
- Solution: [dsa/solutions/d13_graphs/d13_l04_shortest_paths.py](../../dsa/solutions/d13_graphs/d13_l04_shortest_paths.py)
- Tests: [tests/dsa/d13/test_d13_l04_shortest_paths.py](../../tests/dsa/d13/test_d13_l04_shortest_paths.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l04_shortest_paths.py --target=questions -v`

### D13.L05: Disjoint set union

- Level: Intermediate, 30 minutes, priority B
- Prerequisites: D13.L01
- Callables: `DisjointSet` (find, union, connected, size_of)
- Question: [dsa/questions/d13_graphs/d13_l05_disjoint_set.py](../../dsa/questions/d13_graphs/d13_l05_disjoint_set.py)
- Solution: [dsa/solutions/d13_graphs/d13_l05_disjoint_set.py](../../dsa/solutions/d13_graphs/d13_l05_disjoint_set.py)
- Tests: [tests/dsa/d13/test_d13_l05_disjoint_set.py](../../tests/dsa/d13/test_d13_l05_disjoint_set.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l05_disjoint_set.py --target=questions -v`

### D13.L06: Minimum spanning tree with Prim and Kruskal

- Level: Advanced, 45 minutes, priority C
- Prerequisites: D13.L05, D13.L04
- Callables: `kruskal`, `prim`
- Question: [dsa/questions/d13_graphs/d13_l06_minimum_spanning_tree.py](../../dsa/questions/d13_graphs/d13_l06_minimum_spanning_tree.py)
- Solution: [dsa/solutions/d13_graphs/d13_l06_minimum_spanning_tree.py](../../dsa/solutions/d13_graphs/d13_l06_minimum_spanning_tree.py)
- Tests: [tests/dsa/d13/test_d13_l06_minimum_spanning_tree.py](../../tests/dsa/d13/test_d13_l06_minimum_spanning_tree.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l06_minimum_spanning_tree.py --target=questions -v`

### D13.L07: Searching implicit graphs: mazes and the 8-puzzle

- Level: Advanced, 45 minutes, priority C
- Prerequisites: D13.L02
- Callables: `solve_maze`, `is_solvable`, `solve_eight_puzzle`
- Question: [dsa/questions/d13_graphs/d13_l07_state_space_search.py](../../dsa/questions/d13_graphs/d13_l07_state_space_search.py)
- Solution: [dsa/solutions/d13_graphs/d13_l07_state_space_search.py](../../dsa/solutions/d13_graphs/d13_l07_state_space_search.py)
- Tests: [tests/dsa/d13/test_d13_l07_state_space_search.py](../../tests/dsa/d13/test_d13_l07_state_space_search.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l07_state_space_search.py --target=questions -v`

### D13.L08: Topological order with Kahn's algorithm

- Level: Intermediate, 25 minutes, priority A
- Prerequisites: D13.L02
- Callables: `topological_order`
- Question: [dsa/questions/d13_graphs/d13_l08_topological_sort.py](../../dsa/questions/d13_graphs/d13_l08_topological_sort.py)
- Solution: [dsa/solutions/d13_graphs/d13_l08_topological_sort.py](../../dsa/solutions/d13_graphs/d13_l08_topological_sort.py)
- Tests: [tests/dsa/d13/test_d13_l08_topological_sort.py](../../tests/dsa/d13/test_d13_l08_topological_sort.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l08_topological_sort.py --target=questions -v`

### D13.L09: Shortest, longest and counted paths in a DAG

- Level: Advanced, 40 minutes, priority C
- Prerequisites: D13.L08, D13.L04
- Callables: `shortest_paths_dag`, `longest_paths_dag`, `count_paths_dag`
- Question: [dsa/questions/d13_graphs/d13_l09_dag_paths.py](../../dsa/questions/d13_graphs/d13_l09_dag_paths.py)
- Solution: [dsa/solutions/d13_graphs/d13_l09_dag_paths.py](../../dsa/solutions/d13_graphs/d13_l09_dag_paths.py)
- Tests: [tests/dsa/d13/test_d13_l09_dag_paths.py](../../tests/dsa/d13/test_d13_l09_dag_paths.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_l09_dag_paths.py --target=questions -v`

### D13.Q01: Detect a cycle in an undirected graph

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D13.L02
- Callables: `has_cycle_undirected`
- Question: [dsa/questions/d13_graphs/d13_q01_cycle_in_undirected_graph.py](../../dsa/questions/d13_graphs/d13_q01_cycle_in_undirected_graph.py)
- Solution: [dsa/solutions/d13_graphs/d13_q01_cycle_in_undirected_graph.py](../../dsa/solutions/d13_graphs/d13_q01_cycle_in_undirected_graph.py)
- Tests: [tests/dsa/d13/test_d13_q01_cycle_in_undirected_graph.py](../../tests/dsa/d13/test_d13_q01_cycle_in_undirected_graph.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q01_cycle_in_undirected_graph.py --target=questions -v`

### D13.Q02: Count connected land areas in a grid

- Level: Intermediate, 15 minutes, priority A
- Prerequisites: D13.L02
- Callables: `count_islands`
- Question: [dsa/questions/d13_graphs/d13_q02_count_islands.py](../../dsa/questions/d13_graphs/d13_q02_count_islands.py)
- Solution: [dsa/solutions/d13_graphs/d13_q02_count_islands.py](../../dsa/solutions/d13_graphs/d13_q02_count_islands.py)
- Tests: [tests/dsa/d13/test_d13_q02_count_islands.py](../../tests/dsa/d13/test_d13_q02_count_islands.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q02_count_islands.py --target=questions -v`

### D13.Q03: Deep copy a graph with cycles

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D13.L02
- Callables: `clone_graph`
- Question: [dsa/questions/d13_graphs/d13_q03_clone_graph.py](../../dsa/questions/d13_graphs/d13_q03_clone_graph.py)
- Solution: [dsa/solutions/d13_graphs/d13_q03_clone_graph.py](../../dsa/solutions/d13_graphs/d13_q03_clone_graph.py)
- Tests: [tests/dsa/d13/test_d13_q03_clone_graph.py](../../tests/dsa/d13/test_d13_q03_clone_graph.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q03_clone_graph.py --target=questions -v`

### D13.Q04: Can the graph be split into two sides?

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D13.L02
- Callables: `is_bipartite`
- Question: [dsa/questions/d13_graphs/d13_q04_bipartite.py](../../dsa/questions/d13_graphs/d13_q04_bipartite.py)
- Solution: [dsa/solutions/d13_graphs/d13_q04_bipartite.py](../../dsa/solutions/d13_graphs/d13_q04_bipartite.py)
- Tests: [tests/dsa/d13/test_d13_q04_bipartite.py](../../tests/dsa/d13/test_d13_q04_bipartite.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q04_bipartite.py --target=questions -v`

### D13.Q05: Can all courses be completed?

- Level: Intermediate, 10 minutes, priority A
- Prerequisites: D13.L08
- Callables: `can_finish`
- Question: [dsa/questions/d13_graphs/d13_q05_course_prerequisites.py](../../dsa/questions/d13_graphs/d13_q05_course_prerequisites.py)
- Solution: [dsa/solutions/d13_graphs/d13_q05_course_prerequisites.py](../../dsa/solutions/d13_graphs/d13_q05_course_prerequisites.py)
- Tests: [tests/dsa/d13/test_d13_q05_course_prerequisites.py](../../tests/dsa/d13/test_d13_q05_course_prerequisites.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q05_course_prerequisites.py --target=questions -v`

### D13.Q06: Flood fill

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D13.L02
- Callables: `flood_fill`
- Question: [dsa/questions/d13_graphs/d13_q06_flood_fill.py](../../dsa/questions/d13_graphs/d13_q06_flood_fill.py)
- Solution: [dsa/solutions/d13_graphs/d13_q06_flood_fill.py](../../dsa/solutions/d13_graphs/d13_q06_flood_fill.py)
- Tests: [tests/dsa/d13/test_d13_q06_flood_fill.py](../../tests/dsa/d13/test_d13_q06_flood_fill.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q06_flood_fill.py --target=questions -v`

### D13.Q07: Can every room be entered?

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D13.L02
- Callables: `can_visit_all_rooms`
- Question: [dsa/questions/d13_graphs/d13_q07_keys_and_rooms.py](../../dsa/questions/d13_graphs/d13_q07_keys_and_rooms.py)
- Solution: [dsa/solutions/d13_graphs/d13_q07_keys_and_rooms.py](../../dsa/solutions/d13_graphs/d13_q07_keys_and_rooms.py)
- Tests: [tests/dsa/d13/test_d13_q07_keys_and_rooms.py](../../tests/dsa/d13/test_d13_q07_keys_and_rooms.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q07_keys_and_rooms.py --target=questions -v`

### D13.Q08: Time for a signal to reach every vertex

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D13.L04
- Callables: `max_delay`
- Question: [dsa/questions/d13_graphs/d13_q08_network_delay.py](../../dsa/questions/d13_graphs/d13_q08_network_delay.py)
- Solution: [dsa/solutions/d13_graphs/d13_q08_network_delay.py](../../dsa/solutions/d13_graphs/d13_q08_network_delay.py)
- Tests: [tests/dsa/d13/test_d13_q08_network_delay.py](../../tests/dsa/d13/test_d13_q08_network_delay.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q08_network_delay.py --target=questions -v`

### D13.Q09: Evaluate ratios from known equations

- Level: Advanced, 25 minutes, priority C
- Prerequisites: D13.L02
- Callables: `evaluate_ratios`
- Question: [dsa/questions/d13_graphs/d13_q09_evaluate_ratios.py](../../dsa/questions/d13_graphs/d13_q09_evaluate_ratios.py)
- Solution: [dsa/solutions/d13_graphs/d13_q09_evaluate_ratios.py](../../dsa/solutions/d13_graphs/d13_q09_evaluate_ratios.py)
- Tests: [tests/dsa/d13/test_d13_q09_evaluate_ratios.py](../../tests/dsa/d13/test_d13_q09_evaluate_ratios.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q09_evaluate_ratios.py --target=questions -v`

### D13.Q10: Vertices that can never reach a cycle

- Level: Intermediate, 20 minutes, priority C
- Prerequisites: D13.L08
- Callables: `eventual_safe_vertices`
- Question: [dsa/questions/d13_graphs/d13_q10_eventual_safe_vertices.py](../../dsa/questions/d13_graphs/d13_q10_eventual_safe_vertices.py)
- Solution: [dsa/solutions/d13_graphs/d13_q10_eventual_safe_vertices.py](../../dsa/solutions/d13_graphs/d13_q10_eventual_safe_vertices.py)
- Tests: [tests/dsa/d13/test_d13_q10_eventual_safe_vertices.py](../../tests/dsa/d13/test_d13_q10_eventual_safe_vertices.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q10_eventual_safe_vertices.py --target=questions -v`

### D13.Q11: Cheapest journey with limited stops

- Level: Advanced, 25 minutes, priority C
- Prerequisites: D13.L04
- Callables: `cheapest_fare`
- Question: [dsa/questions/d13_graphs/d13_q11_cheapest_fare_with_stops.py](../../dsa/questions/d13_graphs/d13_q11_cheapest_fare_with_stops.py)
- Solution: [dsa/solutions/d13_graphs/d13_q11_cheapest_fare_with_stops.py](../../dsa/solutions/d13_graphs/d13_q11_cheapest_fare_with_stops.py)
- Tests: [tests/dsa/d13/test_d13_q11_cheapest_fare_with_stops.py](../../tests/dsa/d13/test_d13_q11_cheapest_fare_with_stops.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q11_cheapest_fare_with_stops.py --target=questions -v`

### D13.Q12: Count connected groups in a matrix

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D13.L01, D13.L05
- Callables: `count_provinces`
- Question: [dsa/questions/d13_graphs/d13_q12_count_provinces.py](../../dsa/questions/d13_graphs/d13_q12_count_provinces.py)
- Solution: [dsa/solutions/d13_graphs/d13_q12_count_provinces.py](../../dsa/solutions/d13_graphs/d13_q12_count_provinces.py)
- Tests: [tests/dsa/d13/test_d13_q12_count_provinces.py](../../tests/dsa/d13/test_d13_q12_count_provinces.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q12_count_provinces.py --target=questions -v`

### D13.Q13: Is there a path between two vertices?

- Level: Beginner, 10 minutes, priority B
- Prerequisites: D13.L02
- Callables: `path_exists`
- Question: [dsa/questions/d13_graphs/d13_q13_path_exists.py](../../dsa/questions/d13_graphs/d13_q13_path_exists.py)
- Solution: [dsa/solutions/d13_graphs/d13_q13_path_exists.py](../../dsa/solutions/d13_graphs/d13_q13_path_exists.py)
- Tests: [tests/dsa/d13/test_d13_q13_path_exists.py](../../tests/dsa/d13/test_d13_q13_path_exists.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q13_path_exists.py --target=questions -v`

### D13.Q14: Time for a spread to cover a grid

- Level: Intermediate, 15 minutes, priority B
- Prerequisites: D13.L03
- Callables: `minutes_to_spread`
- Question: [dsa/questions/d13_graphs/d13_q14_spread_simulation.py](../../dsa/questions/d13_graphs/d13_q14_spread_simulation.py)
- Solution: [dsa/solutions/d13_graphs/d13_q14_spread_simulation.py](../../dsa/solutions/d13_graphs/d13_q14_spread_simulation.py)
- Tests: [tests/dsa/d13/test_d13_q14_spread_simulation.py](../../tests/dsa/d13/test_d13_q14_spread_simulation.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q14_spread_simulation.py --target=questions -v`

### D13.Q15: Fewest edge reversals so every vertex reaches the root

- Level: Intermediate, 15 minutes, priority C
- Prerequisites: D13.L02
- Callables: `min_reversals`
- Question: [dsa/questions/d13_graphs/d13_q15_reorient_tree_edges.py](../../dsa/questions/d13_graphs/d13_q15_reorient_tree_edges.py)
- Solution: [dsa/solutions/d13_graphs/d13_q15_reorient_tree_edges.py](../../dsa/solutions/d13_graphs/d13_q15_reorient_tree_edges.py)
- Tests: [tests/dsa/d13/test_d13_q15_reorient_tree_edges.py](../../tests/dsa/d13/test_d13_q15_reorient_tree_edges.py)
- Concept note: [dsa/concepts/d13_graphs.md](../../dsa/concepts/d13_graphs.md)
- Run: `uv run pytest tests/dsa/d13/test_d13_q15_reorient_tree_edges.py --target=questions -v`
