# Random Sentence Generator

Reads a weighted context-free grammar from a file and generates random sentences from it, recursively.

**Write-up and live demo:** https://steb.inc/projects/random-sentence-generator

## About

The grammar file defines rules, each with weighted options made of terminals and [variables]. The generator parses it into rule objects and expands a start variable recursively, choosing options at random by weight. The bundled grammar generates random Grin programs.

## Highlights

- Grammar file parser into rule/option objects
- Weighted random choice
- Recursive expansion with generators

## Tech

Python · Context-free grammars · Recursion

## Run it

```bash
python project4.py      # enter: grammar file, how many sentences, start variable
```

## Credits

Author: Youssef Dessouky.

Provided by the course as starter code: `prepare_submission.py`, `project4_sanitycheck.py`.

---

Built at UC Irvine (2024).
