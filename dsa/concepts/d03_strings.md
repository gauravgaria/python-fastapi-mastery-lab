# D03: Strings

## D03.L01: Immutable text

**Idea.** A `str` never changes; methods return new strings. Indexing and slicing work like a
list, `split`/`join` convert between text and parts, and comparison is by Unicode code point.

```python
"".join(parts)  # build once, O(total length)
" ".join(text.split())  # collapse whitespace
text.casefold() == other.casefold()
```

**Complexity.** Most operations are O(n) because they read or copy the text.

**Limitations.** Code points are not user-perceived characters: an emoji or an accented letter
can span several. Normalise (NFKC here) before comparing text from different sources.

## D03.Q01: Vowels and consonants

Decide whether a character is in the alphabet before classifying it. O(n) time, O(1) space.
This policy covers English letters only. It is a variant of
[C03](../../coding_problems/questions/c03_count_vowels.py), which counts only vowels.

## Reused from the coding problems

- Character frequency: [C08](../../coding_problems/questions/c08_frequency_map.py)
- Palindrome: [C02](../../coding_problems/questions/c02_palindrome.py)
- Anagram: [C04](../../coding_problems/questions/c04_anagram.py)
