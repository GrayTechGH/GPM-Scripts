# Rulebook: GPM Programming Ruleset (Clean)

Slug: gpm-rulebook-clean

Version: 2.0.6 Updated: 2026-04-17

Status: Draft

---

## 1) Purpose

A concise, non-redundant rule set for writing clear, efficient, and correct Calibre **General Program Mode (GPM)** templates—optimized for maintainability and predictable behavior.

## 2) Scope & Terms

- **Applies to:** Calibre GPM templates.
- **Control structure:** One `if/elif/else` chain, a `for` loop or a `with … htiw` block.
- **Book context:** `with` makes the book identified by its header expression current for the body. `htiw` restores the previous book.
- **Main path:** Top-level code outside any control structure.
- **Long-RHS variable:** A named variable that holds a pattern or the result of an expression extracted under §3. RHS means right-hand side.

## 3) Caching Rule (cache vs inline)

**Goal:** avoid redundant evaluation while keeping programs readable.

**Top-cache variables.** Subject to the placement and book context rules below, create a top-cache variable after helper declarations when either condition holds.

1. The same execution path references the value at least twice, including at least once on the **main path**.
2. More than one **control structure** references the value (e.g., two distinct `if` chains or multiple `for` loops).

**Use an inline-assigned variable locally** when a value is used **only within a single control structure** and appears **both in its condition and body** (i.e., referenced ≥2× on that one executed path). Prefer the idiom: `if x = expr then …`.

**Inline** a simple expression or a short, readable chain of function calls used only once on the execution path, even on the **main path**.

**Long-RHS exception.** Use a **long-RHS variable** for a heavy regex or a long or complex chain of function calls, even when used only once.

**Placement.** Evaluate expensive expressions only on paths that need them. If only one branch needs a long-RHS variable, assign it inside that branch. Preserve short-circuit evaluation of `&&` and `||`. Reuse the result while its inputs and book context remain unchanged.

**Counting rule:** Count references **per execution path**. Do **not** add counts across mutually exclusive branches of the **same** `if/elif/else` chain.

**Book context.** Count references to book-dependent values separately for each book. When a value depends on the book selected by `with`, evaluate and cache it as needed inside that block.

## 4) Variable Placement & Naming

- Place **top-cache variables** at the top of the program, immediately after helper function declarations.
- Use **inline-assigned variables** only when the value is confined to one control structure (condition + body) and nowhere else.
- Prefer short mnemonic names for short-lived locals; semantic names for cross-structure/top-cached variables.

## 5) Branching & Comparison Discipline

- Use equality/ordering operators when they express intent; use regex only for pattern matching needs.
- For numeric intent, use the numeric comparison operators (the `#` forms).
- For list-valued fields, prefer `inlist_field` for correctness and performance.

## 6) Regex Hygiene

- Escape metacharacters when interpolating metadata into regex patterns.
- Anchor when you need exact/boundary-constrained matches; normalize variants (e.g., NBSP → space) **before** matching if relevant.
- Apply §3 to complex regex patterns.

## 7) Loops & Rendering

- Use `for … in … : … rof` for iteration. A field lookup name uses the field’s configured separator. A list string splits on commas by default or on the specified `separator`. A `range` loop forbids `separator`.
- A loop yields the last body expression’s value. To render multiple items, build the output and its punctuation explicitly.
- `break` exits the loop. `continue` skips to the next iteration. Inside a helper, `return` exits the helper and passes its value to the caller. Outside a helper, `return` ends the template.

## 8) String & Path Construction

- Build paths with explicit separators (`'/'`).
- Prefer the `&` operator for string concatenation instead of the `strcat()` function, unless you’re joining a dynamic number of arguments.
- Sanitize/normalize metadata that might contain separators or illegal filesystem characters **before** concatenation.
- Apply §3 to transforms such as article shifting and multi-step `re()` cleanup.

## 9) Helper Functions (`def … fed`)

Call a helper by name with its arguments in parentheses. GPM has no `call` keyword.

**Counting occurrences.** Count each place the snippet appears in the source, including the original occurrence. A snippet written once inside a loop counts once, regardless of how many times the loop runs.

**Counting lines.** Count logical lines in one occurrence. A statement wrapped across several lines counts as one line. Exclude comments, blank lines and closing keywords such as `fi`, `rof`, `htiw` and `fed`.

**Extraction thresholds.** Do not create a single-use helper. For a single occurrence, follow §3. For repeated logic, use the table unless the parameterized variant exception applies.

| Logical lines per occurrence | Minimum occurrences, including the original |
| --- | --- |
| 2 | 4 |
| 3 | 3 |
| 4 or more | 2 |

**Parameterized variants.** When only the input field or variable changes in a multi-step sequence, extract a helper at **two occurrences** and pass the input as a parameter.

**Example.** The helper below trims whitespace, collapses repeated whitespace and converts text to lowercase. Its three logical lines would normally require three occurrences. Two suffice here because only the input changes from `title` to `series`.

```python
program:
  def normalize_text(value):
    trimmed = re(value, '^\s+|\s+$', '');
    spaced = re(trimmed, '\s+', ' ');
    lowercase(spaced)
  fed;

  normalize_text($title) & '|' & normalize_text($series)
```

- **Declaration order:** Place all helper functions **before** any top-cache variables. Within helpers, ensure any callee is declared earlier than its caller. Consolidate or refactor if mutual dependencies arise.
- Prefer pure helpers (return a value; avoid hidden dependencies).
- Use `return` to end function evaluation early when appropriate.

## 10) Performance Hints

- Follow §3 for repeated `field()` and `re()` calls and for expensive work in conditions.
- Prefer `inlist_field` over manual splits for multi-valued custom columns.

## 11) Commenting & Formatting

- Indent to show the structure of the program.
- **Comments must be on their own line.** Trailing comments on code lines are invalid in GPM.
- **One statement per line.** Don’t chain statements with `;` on the same line.
- **Semicolons.** Use `;` between consecutive expressions in each expression list. Omit it after the last expression of each list. Apply this independently to the program body, each conditional branch, loop body, helper body, `with` body, parenthesized expression list and individual function argument.
- Keep lines short. Follow §3 when extracting expressions.

The following fragments assume that `b` and `c` already have values.

**Good**

```python
# set a from b
a = b;
# prepare b
b = c
```

**Bad — invalid GPM.** The comment follows code on the same line.

```python
a = b; # set a
b = c
```

**Bad — style violation.** GPM allows both assignments on one line. This rulebook requires separate lines.

```python
a = b; b = c
```

## 12) Pre-flight Checklist

1. **Caching.** Check the choice between inlining, inline-assigned variables and top-cache variables against §3.
2. **Long-RHS variables.** Confirm that every expression meeting the criteria in §3 has a named variable.
3. Per-path counting: No cross-branch counting within the same if/elif/else chain; count uses per executed path.
4. **Branch order.** Order `if` and `elif` conditions so the intended branch matches first. When reordering preserves behavior, prefer inexpensive tests or those most likely to match. Reserve `else` for the fallback.
5. Paths: Use explicit '/' and sanitize metadata that may contain separators or illegal filesystem characters before concatenation.
6. **Transforms.** Check the placement and reuse of expensive transforms against §3.
7. **Loops.** Check how the input is split and how the output is assembled. Confirm that `break`, `continue` and `return` skip only the intended work.
8. Early exit: Any return is intentional and safe.
9. **Final value.** Verify that the last top-level expression returns the intended value. Remove any temporary `print()` calls used for debugging.
10. No trailing `#` after a statement; comments must be on their own lines.
11. One statement per line (no `...; ...` on the same line).
12. Check built-in names, aliases and argument counts against the local GPM Function Reference. It takes precedence over the online manual and installed calibre versions until explicitly updated.
13. **Declaration order:** Helpers declared before top-cache variables; within helpers, callees declared before callers (no cycles).
14. **Semicolons.** Verify that consecutive expressions are separated by `;` and that every expression list omits its final semicolon.

## 13) Instructions for AI assistants

### Source precedence

Use the GPM documents supplied in the workspace or chat for routine writing, revision and review. They take precedence over model memory and conventions from other languages. Do not look up the online manual for routine code requests.

Consult the documents in this order. If they disagree, use the document that governs the question.

1. [GPM Grammar Reference](GPM%20Grammar%20Reference.md) governs syntax, evaluation and return values.
2. This rulebook governs style, caching, helper extraction and review.
3. Use [GPM Reference Samples](GPM%20Reference%20Samples.md) for patterns and presentation. Check adapted examples against the grammar, rules and function reference.
4. [GPM Function Reference](gpm_function_reference_calibre_9_20.md) is the allow-list for built-ins, aliases, signatures and argument counts. Preserve its local corrections even if an installed Calibre version or the online manual differs.

Check syntax against the grammar and every built-in call against the function reference, even when copying a sample. A familiar name, operator or argument order from Python or another language is insufficient evidence that GPM supports it.

If a detail is undocumented, use a documented alternative where possible. If the answer depends on a missing reference, ask for the relevant document or excerpt. State any remaining uncertainty.

Consult the online manual or other external sources only when the user requests research, verification of a discrepancy or a proposed reference update. Report differences separately. Neither an external source nor a successful test changes the adopted references.

### Write, revise or review

- **Write.** Identify the intended result, available fields and execution context. Confirm lookup names, field types and separators when they affect the result. Ask for missing information that changes the solution. State any assumptions.
- **Revise.** Preserve existing behavior outside the requested change. Add project rules or canonical examples only when explicitly requested.
- **Review.** Leave the source unchanged unless edits are requested. Identify the affected line or expression, explain the consequence and suggest a correction. Distinguish invalid GPM, project style violations and optional improvements.

### Check and present the result

- Apply §12 and the lint appendix. Trace the final value and any early returns. Check relevant edge cases, including empty fields, multiple list items and changes of book context. Remember that `''` is false and `'0'` is true in a condition.
- **Static review.** For routine requests, static review against the supplied GPM references is sufficient. Identify any behavior that remains unverified.
- **Execution testing.** Test in Calibre when it is available and doing so would help verify the result. Report only tests you actually ran. Give the Calibre version and inputs, then compare the results with the expected output.
- Use the rulebook’s terms consistently, including *top-cache variable*, *inline-assigned variable*, *long-RHS variable*, *main path* and *control structure*.
- Write Calibre GPM. Begin complete templates with `program:` and label partial examples as fragments. Use a `python` fence for syntax highlighting only. Keep explanations concise.

```python
program:
  if series = field('series') then
    series
  else
    field('title')
  fi
```

## Appendix: Lint & QA

Apply these checks to GPM source. When reviewing Markdown, isolate each GPM block and respect its designation as a template, fragment or deliberately invalid example. A raw regex match alone cannot establish a violation.

### Comments and statements

1. **Recognize tokens first.** Track line numbers and the boundaries of single- and double-quoted strings. Treat punctuation and apparent calls inside strings as data. Ignore comment text. Retain string literals as expressions when checking separators and counting arguments.
2. **Check comments.** Outside strings, a comment starts with `#` at the beginning of a line, optionally preceded by spaces or tabs. Recognize custom field references (`$#name`, `$$#name`) and numeric comparison operators such as `==#` and `>#` before checking for stray `#` characters. A trailing comment is an error even without a preceding `;`. Move it to its own line.
3. **Check each expression list separately.** Use the grammar to identify the program body, each branch, each loop, helper or `with` body, parenthesized lists and individual function arguments. Require a `;` between consecutive expressions in the same list. Omit it after the last expression of each list (§12, item 14). A closing keyword takes a following `;` only when it ends an expression followed by another in the enclosing list.
4. **Check physical lines.** Report a style violation when one expression ends and the next in the same list begins on the same line. A wrapped expression is still one expression. Do not count a trailing comment as a second statement.

### Helpers and built-ins

1. **Identify calls using the grammar.** Distinguish a call from a helper declaration, a control keyword followed by a parenthesized condition and a grouping expression. Record helper names, parameters, defaults and declaration positions.
2. **Count arguments at the current call level.** Only commas separating that call’s arguments increase its argument count. Ignore commas in strings and nested calls. A sequence of expressions within one argument supplies one value. An empty argument list supplies zero arguments.
3. **Check local helpers against their declarations.** Require declaration before use and check the order in §9. Omitted arguments use their defaults or `''`. Extra arguments are errors. A declared helper needs no built-in entry.
4. **Check built-ins against the local function reference.** Resolve aliases to their primary entries. Check the complete signature, including argument roles, optional groups, alternative counts and repeating pairs or triples. Accept zero arguments only where listed. Report an unknown name only after checking both local helpers and the allow-list.

### Report findings

- **Error.** Identify the violated grammar rule or unsupported call. For an argument mismatch, give the actual count and the allowed signature.
- **Style violation.** Cite the rulebook section and suggest the smallest correction. A template can run in Calibre and still violate project style.
- **Needs review.** Flag checks that depend on unavailable field definitions, runtime values or generated code. State what could not be verified.

## Change Log

- **2025-09-17** — Initial clean rulebook (no examples).
- **2025-09-19** — Revised helper function rules; removed tiny inline idioms note.
- **2025-09-20** — Added Meta Rules; updated terminology to “variable.”
- **2025-09-21** — Added checklist for valid functions; grouped lint guardrails.
- **2025-09-21** — Clarified order: helpers before top-cache vars; updated §3, §4.
- **2026-04-17** — Corrected typos in examples and transcription errors.
- **2026-12-13** — Revised the rules for Calibre 9.20.
  - Added `with … htiw` to control structures and clarified how book context affects caching.
  - Clarified when to inline single-use expressions and when to use top-cache or long-RHS variables. Consolidated the guidance in §3 to preserve short-circuit evaluation and avoid unnecessary work.
  - Corrected how `separator` splits loop input and how `return` behaves inside and outside helpers.
  - Clarified `def … fed` syntax, logical line counts and source occurrences. Added the two-occurrence exception for parameterized variants and a worked example.
  - Corrected formatting examples, applied semicolon rules to each expression list and updated the checklist to preserve first-match branch order.
  - Replaced platform-specific instructions with guidance for all agents. Gave the supplied references priority over model memory and distinguished static review from Calibre execution tests.
  - Replaced regex-only lint checks with guidance for recognizing strings, comments, helpers and built-in calls. Added checks for aliases and argument counts against the local function reference.
