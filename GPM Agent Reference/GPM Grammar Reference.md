# General Program Mode (GPM) — Grammar Reference

Verified against [Calibre 9.20.0 — General Program Mode](https://manual.calibre-ebook.com/template_lang.html#general-program-mode) on 2026-12-13.

## Program structure

A GPM template starts with `program:` followed by an `expression_list`. Use `;` between
expressions in a list. Each `top_expression` has a value. The list yields the last
value evaluated. At the top level, this is the template result unless `return` exits early.

## Formal grammar

Brackets mark optional parts, `[ … ]*` means zero or more repetitions, and `|` separates alternatives.

**Editorial corrections to the manual.** The `expression` rule includes `with_expr`,
which the manual defines separately, and restores the missing `|` after `return_stmt`
so a parenthesized expression list stands on its own.

```text
program         ::= 'program:' expression_list
expression_list ::= top_expression [ ';' top_expression ]*
top_expression  ::= or_expression
or_expression   ::= and_expression [ '||' and_expression ]*
and_expression  ::= not_expression [ '&&' not_expression ]*
not_expression  ::= [ '!' not_expression ]* | concatenate_expr
concatenate_expr::= compare_expr [ '&' compare_expr ]*
compare_expr    ::= add_sub_expr [ compare_op add_sub_expr ]
compare_op      ::= '==' | '!=' | '>=' | '>' | '<=' | '<' |
                    'in' | 'inlist' | 'inlist_field' |
                    '==#' | '!=#' | '>=#' | '>#' | '<=#' | '<#'
add_sub_expr    ::= times_div_expr [ add_sub_op times_div_expr ]*
add_sub_op      ::= '+' | '-'
times_div_expr  ::= unary_op_expr [ times_div_op unary_op_expr ]*
times_div_op    ::= '*' | '/'
unary_op_expr   ::= [ add_sub_op unary_op_expr ]* | expression
expression      ::= identifier | constant | function | assignment | field_reference |
                    if_expr | for_expr | with_expr | break_expr | continue_expr | return_stmt |
                    '(' expression_list ')' | function_def
field_reference ::= '$' [ '$' ] [ '#' ] identifier
identifier      ::= id_start [ id_rest ]*
id_start        ::= letter | underscore
id_rest         ::= id_start | digit
constant        ::= " string " | ' string ' | number
function        ::= identifier '(' expression_list [ ',' expression_list ]* ')'
function_def    ::= 'def' identifier '(' top_expression [ ',' top_expression ]* ')' ':'
                    expression_list 'fed'
assignment      ::= identifier '=' top_expression
if_expr         ::= 'if' condition 'then' expression_list
                    [ elif_expr ] [ 'else' expression_list ] 'fi'
condition       ::= top_expression
elif_expr       ::= 'elif' condition 'then' expression_list elif_expr | ''
for_expr        ::= for_list | for_range
for_list        ::= 'for' identifier 'in' list_expr
                    [ 'separator' separator_expr ] ':' expression_list 'rof'
for_range       ::= 'for' identifier 'in' range_expr ':' expression_list 'rof'
range_expr      ::= 'range' '(' [ start_expr ',' ] stop_expr
                    [ ',' step_expr [ ',' limit_expr ] ] ')'
with_expr       ::= 'with' top_expression ':' expression_list 'htiw'
list_expr       ::= top_expression
break_expr      ::= 'break'
continue_expr   ::= 'continue'
return_stmt     ::= 'return' top_expression
separator_expr  ::= top_expression
start_expr      ::= top_expression
stop_expr       ::= top_expression
step_expr       ::= top_expression
limit_expr      ::= top_expression
```

## Values and identifiers

- Quote strings with single or double quotes. Numbers and their string forms are interchangeable. The operator determines how to interpret them.
- In a condition, only the empty string `''` is false. Every non-empty value, including `'0'`, is true.
- Identifiers begin with a letter or underscore. Later characters may also be digits.
- Use spaces and line breaks between tokens as needed. A comment occupies a line beginning with `#`, optionally preceded by spaces or tabs.

## Operator precedence

Use parentheses to override this order (highest first). Binary operators of equal precedence evaluate left to right unless indicated.

1. Calls, constants, parenthesized lists, statement expressions, assignments and field references
2. Unary `+` and `-` (right to left)
3. Multiplication `*` and division `/`
4. Addition `+` and subtraction `-`
5. Comparisons (non-associative, so `a < b < c` is a syntax error)
6. String concatenation `&`
7. Logical NOT `!` (true for a false operand)
8. Logical AND `&&` (both true, short-circuits on a false left operand)
9. Inclusive OR `||` (either or both true, short-circuits on a true left operand)

Arithmetic returns an integer for a whole-number result. Comparisons and logical operators
return `'1'` for true and `''` for false.

## Relational operators

| Operators | Comparison |
| --- | --- |
| `==`, `!=`, `<`, `<=`, `>`, `>=` | Case-insensitive lexical order, even for digits. |
| `==#`, `!=#`, `<#`, `<=#`, `>#`, `>=#` | Both operands must be numeric. The exceptions `''` and `'None'` count as zero. |
| `in` | Search the right-hand string for a match. |
| `inlist` | Match any item in the comma-separated string on the right. |
| `inlist_field` | The right operand gives a field lookup name. Match any item using the field’s own separator. |

For all three `in` operators the left operand is a case-insensitive regular expression.
Use `^` and `$` to match the entire value or item. For list-valued fields, `inlist_field`
avoids converting the field to a string and splitting it again.

## Field references

| Value | Standard field | Custom field |
| --- | --- | --- |
| Formatted | `$name` ≡ `field('name')` | `$#genre` ≡ `field('#genre')` |
| Raw | `$$name` ≡ `raw_field('name')` | `$$#my_int` ≡ `raw_field('#my_int')` |

The lookup name is literal. `$#c` always reads `#c`. If variable `c` holds the full
lookup name (including `#` for a custom field), use `field(c)` or `raw_field(c)`.

## Control flow

### Conditions — `if … fi`

Each condition is a single `top_expression` with no separating `;`. Each branch is an `expression_list`.
Test `if` and any `elif` conditions in order. Run only the first matching branch,
falling back to the optional `else`. The result is the branch’s last value, or `''`
if no branch runs. You can nest an `if`, assign its result or pass it to a function.
The words `if`, `then`, `elif`, `else` and `fi` are reserved.

### Iteration — `for … rof`

- **Field.** If the source evaluates to a valid lookup name, fetch that field and use its configured separator.
- **List.** Otherwise split the source string on commas or on the value of the optional `separator` expression.
- **Range.** `range([start,] stop[, step[, limit]])` generates numbers. The limit caps the list length. A range forbids `separator`.

Assign each item to the loop variable and evaluate the body. `continue` skips to the
next item and `break` exits the loop. The loop yields the last body expression’s value.

### Book context — `with … htiw`

Evaluate the header expression to obtain an integer Calibre book ID. Make that book
current for the body, then restore the previous book. The result is the body’s last
value, or `''` if the body was never evaluated.

## Assignment and return

- `name = top_expression` stores and yields the right-hand value.
- `return top_expression` immediately returns that value to the caller of a local function. At the top level it ends the template with that value.

## Functions

Calls can nest. Each argument is an `expression_list` that supplies its last value.
Supply the first `value` argument explicitly whenever the function expects it.
The published `function` rule shows at least one argument, but some built-ins
also allow an empty argument list, as in the manual’s `selected_books()` call.

Define local functions with `def … fed` before calling them. Bind arguments to parameters
by position from left to right. An omitted argument uses its parameter’s default
(`a = 25`, for example) or `''` if none is declared. Extra arguments are an error.
The function yields its body’s last value unless it exits earlier with `return`.

See the [built-in function reference](gpm_function_reference_calibre_9_20.md) for signatures
and the [sample compendium](GPM%20Reference%20Samples.md) for complete templates.
