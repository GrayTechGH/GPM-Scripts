# GPM Sample Compendium

**Document Slugs:** gpm-reference-samples, gpm-samples, gpm-examples, gpm-snippets



**Preface**\
This compendium is designed for both human readers and AI code generators. Each example includes:

- A plain-English description so humans can understand what the program does.
- A slug identifier, inputs, and outputs so AIs can reference and adapt examples programmatically.
- Code blocks fenced as `python` but containing GPM code inside, to ensure clarity.

Some examples use custom fields (e.g., `#genre`, `#mybool`). When writing your own code, don’t assume those fields exist unless you’ve created them. Default to built-in fields instead.

## Table of Contents

- [If Variants](#if-variants)
  - [if (slug: if-basic)](#if-slug-if-basic)
  - [Nested if (slug: if-nested-mybool)](#nested-if-slug-if-nested-mybool)
  - [All of these are equivalent (slug: if-equivalents)](#all-of-these-are-equivalent-slug-if-equivalents)
- [Series or Title](#series-or-title)
- [Normalize Genres After the First Dot](#normalize-genres-after-the-first-dot)
- [Approximate Duration](#approximate-duration)
- [Publication Date → Era](#publication-date--era)
- [Detect Author Surname in Publisher](#detect-author-surname-in-publisher)
- [Relational & Logical Examples](#relational--logical-examples)
- [Save to Disk — Move Leading Articles to the End](#save-to-disk--move-leading-articles-to-the-end)

---

## If Variants

### if (slug: if-basic)

**Inputs:** series field\
**Output:** "yes" if present, "no" otherwise

```python
program:
  if field('series') then 'yes' else 'no' fi
```

Block form that also shows branching into two variables, then concatenates them:

```python
program:
  if field('series') then
      a = 'yes';
      b = 'no'
  else
      a = 'no';
      b = 'yes'
  fi;
  strcat(a, '-', b)
```

---

### Nested if (slug: if-nested-mybool)

**Inputs:** series field, custom column `#mybool` (yes/no)\
**Output:** "yes", "no", or "no series"

```python
program:
  if field('series') then
    if check_yes_no('#mybool', '0', '0', '1') then
      'yes'
    else
      'no'
    fi
  else
    'no series'
  fi
```

---

### All of these are equivalent (slug: if-equivalents)

**Inputs:** series field\
**Output:** "foo" if present, "bar" otherwise

```python
program: if field('series') then 'foo' else 'bar' fi
```

```python
program:
  if field('series') then
    a = 'foo'
  else
    a = 'bar'
  fi;
  a
```

```python
program:
  a = if field('series') then 'foo' else 'bar' fi;
  a
```

---

## Series or Title

### series-or-title (slug: series-or-title)

**Inputs:** `series`, `title`\
**Output:** the `series` value if present, otherwise the `title` value

```python
program:
  if series = field('series') then
    series
  else
    field('title')
  fi
```

---

## Normalize Genres After the First Dot

### genre-normalize-after-dot (slug: genre-normalize-after-dot)

Remove the first level of each dotted genre. Keep later levels and leave undotted genres intact. Discard empty results, remove duplicates case-insensitively and sort in ascending order.

**Inputs:** list-valued custom column `#genre` (items like `foo.bar`)\
**Output:** comma-separated string of unique normalized genres

```python
program:
  suffix_pattern = '^(?:[^.]*\.)?(.*)$';
  genres = list_re(raw_list('#genre', ','), ',', suffix_pattern, '\1');
  list_sort(list_remove_duplicates(genres, ','), 0, ',')
```

---

\
## Publication Date → Era

### pubdate-to-era (slug: pubdate-to-era)

Convert a book’s publication date into a century or decade label suitable for lexical sorting.

**Inputs:** `pubdate`\
**Output:**

- *Empty* → `''`
- *Before 1900* → century (`01 cen.`, `02 cen.`, … `19 cen.`)
- *1900 +* → decade (`1900s`, `1910s`, … `2020s`)
- *Centuries* are prefixed with an invisible zero-width joiner (`\u200d`) to ensure they sort before decades.

```python
program:
  if (p = field('pubdate')) != '' then
    y = format_date(p, 'yyyy');

    if y <# 1900 then
      c = floor((y - 1) / 100) + 1;
      # \u200d added for sorting before digits
      ' ‍' & substr('0' & c, -2, 0) & ' cen.'
    else
      d = floor(y / 10) * 10;
      d & 's'
    fi
  fi
```

**Notes**

- Uses `format_date()` for numeric year extraction.
- Pads centuries to two digits for clean lexical alignment.
- `\u200d` (zero-width joiner) makes all centuries sort together before any decade strings.

---

## Detect Author Surname in Publisher

### detect-author-surname-in-publisher (slug: detect-author-surname-in-publisher)

**Inputs:** `authors`, `author_sort`, `publisher`\
**Output:** `'1'` if the best-guess surname of the first listed author appears in `publisher` as a full word, otherwise `''`

```python
program:
  first_sort = list_item(field('author_sort'), 0, '&');
  surname = if ',' in first_sort then
    list_item(first_sort, 0, ',')
  else
    re(list_item(field('authors'), 0, '&'), '^.*\s+', '')
  fi;

  if surname then
    # Escape regex metacharacters before adding the word boundaries.
    escaped = re(surname, '([.^$*+?()\[\]{}|\\])', '\\\1');
    pattern = '(?<!\w)' & escaped & '(?!\w)';
    pattern in re(field('publisher'), '\u00A0', ' ')
  fi
```

**Notes**

- Prefer the text before the comma in the first `author_sort` entry. Otherwise use the last word of the first displayed author name.
- The replacement `\\\1` prefixes each captured metacharacter with a literal backslash.
- `(?<!\w)` and `(?!\w)` prevent matches next to letters, digits or underscores. The `in` operator matches case-insensitively.
- Normalize non-breaking spaces in `publisher` before matching.

---

## Relational & Logical Examples

### relational-and-logical-examples (slug: relational-and-logical-examples)

**String equality**

```python
program: field('series') == 'foo'
```

**Regex match on a field**

```python
program: 'f.o' in field('series')
```

**Regex membership in a list-valued field**

```python
program: 'science' inlist field('#genre')
```

**Exact match with anchors**

```python
program: '^science$' inlist field('#genre')
```

**Regex membership in authors string**

`$authors` is valid shorthand for `field('authors')`. Prefer `field('authors')` in new or revised templates (§4).

```python
program: 'asimov' inlist $authors
```

**Regex membership using field semantics**

```python
program: 'asimov' inlist_field 'authors'
```

**Ends-with match on author**

```python
program: 'asimov$' inlist_field 'authors'
```

**Inequality + ternary style**

```python
program: if field('series') != 'foo' then 'bar' else 'mumble' fi
```

**OR with two explicit equals**

```python
program: if field('series') == 'foo' || field('series') == '1632' then 'yes' else 'no' fi
```

**Equivalent using regex**

```python
program: if '^(foo|1632)$' in field('series') then 'yes' else 'no' fi
```

**Lexical vs numeric comparison**

```python
program: if 11 > 2 then 'yes' else 'no' fi
```

```python
program: if 11 ># 2 then 'yes' else 'no' fi
```

---

## Save to Disk — Move Leading Articles to the End

### move-articles-series-and-title (slug: move-articles-series-and-title)

**Goal:** For save-to-disk paths, move an initial `The / A / An` in both series-folder and title to the end (e.g., `The Expanse` → `Expanse, The`).\
**Inputs:** `series`, raw `title`\
**Output:** `Series, The/Title, The` (if series exists) otherwise `Title, The`

```python
program:
  def path_component(value):
    unsafe = '[\\/:*?"<>|\x00-\x1f]|[. ]+$';
    shifted = re(value, '^(the|an|a)\s+(.+)$', '\2, \1');
    re(shifted, unsafe, '_')
  fed;

  if series = field('series') then
    path_component(series) & '/'
  fi & path_component(raw_field('title'))
```

**Notes**

- `re()` matches articles case-insensitively. The required whitespace after the article keeps `A.I.` intact.
- Uses `raw_field('title')` to avoid any automatic title formatting.
- Both fields use the same two steps, so the helper meets the parameterized variant rule in §9. It moves the article and replaces unsafe characters with `_` before the template joins the path components.
- The template replaces embedded path separators, common reserved characters, control characters and trailing spaces or periods. Only the explicit `/` creates a folder boundary.

