# Reference for all built-in GPM language functions — calibre 9.20.0 documentation

This local reference is the authoritative allow-list for GPM built-ins, aliases and supported calls until explicitly updated. It takes precedence over the [online manual](https://manual.calibre-ebook.com/generated/en/template_ref.html) and installed versions of calibre.

### Key

Format used for each function:
**name —** *arg count range* **—** `signature` **—** DESCRIPTION [#anchor_id]

- **Arg count range:**

  - “n arguments” = exactly n
  - “n–m arguments” = every count from n through m
  - “n–infinite arguments” = every count from n upwards
  - “2 or 4 arguments” = only those counts
  - “3, 5, 7, … arguments” = start at 3 and add pairs. “3, 6, 9, … arguments” adds triples.

- **Signature notation:**

  - `[...]` marks an optional argument or group. Nested brackets indicate successive optional arguments.
  - `[...]*` repeats the group zero or more times.
  - `[...]+` repeats the group one or more times.
  - `id[=expression]` counts as one argument with an optional assignment.
  - Commas separate arguments. Spaces around punctuation are insignificant.
  - Alternative signatures and their counts appear in the same order, separated by “or”.
  - **Aliases** beneath a function accept the same arguments and return the same results as the primary name.
  - `[#anchor_id]` identifies the corresponding section of the online manual.


## Arithmetic

**add —** *1–infinite arguments* — `add(x[, y]*)` — Sums the numeric arguments. Prefer the `+` operator. [#add]

**ceiling —** *1 argument* — `ceiling(value)` — Returns the smallest integer greater than or equal to the value. [#ceiling]

**divide —** *2 arguments* — `divide(x, y)` — Divides x by y. Prefer the `/` operator. [#divide]

**floor —** *1 argument* — `floor(value)` — Returns the largest integer less than or equal to the value. [#floor]

**fractional_part —** *1 argument* — `fractional_part(value)` — Returns the signed fractional part of a number. [#fractional-part]

**mod —** *2 arguments* — `mod(value, y)` — Returns the remainder of dividing value by y, truncated to an integer. [#mod]

**multiply —** *1–infinite arguments* — `multiply(x[, y]*)` — Multiplies the numeric arguments. Prefer the `*` operator. [#multiply]

**round —** *1 argument* — `round(value)` — Rounds the value to the nearest integer. [#round]

**subtract —** *2 arguments* — `subtract(x, y)` — Subtracts y from x. Prefer the `-` operator. [#subtract]


## Boolean

**and —** *1–infinite arguments* — `and(value[, value]*)` — Returns '1' if every argument is non-empty, otherwise ''. Evaluates all arguments, unlike `&&`. [#and]

**not —** *1 argument* — `not(value)` — Returns '1' for an empty value and '' otherwise. The `!` operator is equivalent. [#not]

**or —** *1–infinite arguments* — `or(value[, value]*)` — Returns '1' if any argument is non-empty, otherwise ''. Evaluates all arguments, unlike `||`. [#or]


## Case changes

**capitalize —** *1 argument* — `capitalize(value)` — Converts the first letter to uppercase and the rest to lowercase. [#capitalize]

**lowercase —** *1 argument* — `lowercase(value)` — Converts the text to lowercase. [#lowercase]

**titlecase —** *1 argument* — `titlecase(value)` — Converts the text to title case. [#titlecase]

**uppercase —** *1 argument* — `uppercase(value)` — Converts the text to uppercase. [#uppercase]


## Database functions

**annotation_count —** *0 arguments* — `annotation_count()` — Returns the book’s annotation count or '' if there are none. Requires the GUI or Content server. [#annotation-count]

**approximate_formats —** *0 arguments* — `approximate_formats()` — Lists uppercase format names from the database without checking the files on disk. Requires the GUI. [#approximate-formats]

**book_count —** *2 arguments* — `book_count(query, use_vl)` — Counts matching books, ignoring virtual libraries when use_vl is 0. Composite columns require `allow_template_database_functions_in_composites`. [#book-count]

**book_values —** *4 arguments* — `book_values(column, query, sep, use_vl)` — Joins distinct column values from matching books with sep, ignoring virtual libraries when use_vl is 0. Composite columns require `allow_template_database_functions_in_composites`. [#book-values]

**extra_file_modtime —** *2 arguments* — `extra_file_modtime(file_name, format_string)` — In the GUI or Content server, returns a formatted time or epoch seconds for an empty format. A missing file returns `1.0` in calibre 9.20.0. [#extra-file-modtime]

**extra_file_names —** *1–2 arguments* — `extra_file_names(sep[, pattern])` — Lists extra files in the book’s data folder using sep, optionally filtered by a case-insensitive regex. Requires the GUI or Content server. [#extra-file-names]

**extra_file_size —** *1 argument* — `extra_file_size(file_name)` — Returns the extra file’s size in bytes or -1 if missing. Requires the GUI or Content server. [#extra-file-size]

**formats_modtimes —** *1 argument* — `formats_modtimes(date_format_string)` — Lists each format and its formatted modification time as comma-separated `FMT:DATE` pairs. [#formats-modtimes]

**formats_path_segments —** *5 arguments* — `formats_path_segments(with_author, with_title, with_format, with_ext, sep)` — Joins the requested parts of a book’s library path using sep. [#formats-path-segments]

**formats_paths —** *0–1 arguments* — `formats_paths([separator])` — Lists formats and full paths as `FMT:PATH` pairs, using a comma by default. [#formats-paths]

**formats_sizes —** *0 arguments* — `formats_sizes()` — Lists formats and byte sizes as comma-separated `FMT:SIZE` pairs. [#formats-sizes]

**get_link —** *2 arguments* — `get_link(field_name, field_value)` — Returns the link attached to a field value or '' if absent. Requires the GUI or Content server. [#get-link]

**get_note —** *3 arguments* — `get_note(field_name, field_value, plain_text)` — Returns a field value’s note as HTML, as plain text when plain_text is 1, or '' if absent. Requires the GUI or Content server. [#get-note]

**has_extra_files —** *0–1 arguments* — `has_extra_files([pattern])` — Counts extra files matching the optional case-insensitive regex, returning '' for none. Requires the GUI or Content server. [#has-extra-files]

**has_note —** *2 arguments* — `has_note(field_name, field_value)` — Returns '1' or '' for a specific value, or lists values with notes when field_value is empty. Requires the GUI or Content server. [#has-note]

**reading_progress —** *1–5 arguments* — `reading_progress(book_id[, user[, output_fmt[, which[, fmt]]]])` — Returns reading progress for a book, optionally filtering by user and format. Choose the most recent or furthest position and display pages, percent or a fraction. [#reading-progress]


## Date functions

**date_arithmetic —** *2–3 arguments* — `date_arithmetic(value, calc_spec[, fmt])` — Applies the time adjustments in calc_spec to a date, returning ISO format unless fmt is supplied. [#date-arithmetic]

**days_between —** *2 arguments* — `days_between(date1, date2)` — Returns date1 minus date2 in days, or '' for invalid dates. [#days-between]

**today —** *0 arguments* — `today()` — Returns the current date and time. [#today]


## Formatting values

**f_string —** *1 argument* — `f_string(string)` — Evaluates GPM expressions inside braces using the current book and local variables, inserting their results into the string. [#f-string]

**finish_formatting —** *4 arguments* — `finish_formatting(value, format, prefix, suffix)` — Applies a template format, prefix and suffix to the value. [#finish-formatting]

**format_date —** *2 arguments* — `format_date(value, format_string)` — Formats a date string using calibre date codes. ISO input avoids ambiguous dates. [#format-date]

**format_date_field —** *2 arguments* — `format_date_field(field_name, format_string)` — Formats a date field directly by lookup name, avoiding conversion through a date string. [#format-date-field]

**format_duration —** *2–3 arguments* — `format_duration(value, template[, largest_unit])` — Formats seconds using the template’s time units, optionally limiting the largest unit shown. [#format-duration]

**format_number —** *2 arguments* — `format_number(value, template)` — Formats a number using a Python format specification, returning '' if formatting fails. [#format-number]

**human_readable —** *1 argument* — `human_readable(value)` — Converts a byte count to a readable size in KB, MB or larger units. [#human-readable]

**rating_to_stars —** *2 arguments* — `rating_to_stars(value, use_half_stars)` — Converts a rating from 0 to 5 into stars, allowing half stars when use_half_stars is 1. [#rating-to-stars]


## GUI functions

**selected_books —** *0 arguments* — `selected_books()` — Lists selected book IDs in GUI selection order. Calibre 9.20 GPM accepts no sorting arguments despite the published signature. [#selected-books]

**selected_column —** *0 arguments* — `selected_column()` — Returns the lookup name of the column containing the selected cell. Requires the GUI. [#selected-column]

**show_dialog —** *1 argument* — `show_dialog(html_or_text)` — Displays text or HTML and returns '1' for OK or '' for Cancel. Requires the GUI. [#show-dialog]

**sort_book_ids —** *3, 5, 7, … arguments* — `sort_book_ids(book_ids, sorted_by, ascending[, sorted_by, ascending]*)` — Sorts book IDs by successive column and direction pairs, with 1 for ascending order. Requires the GUI. [#sort-book-ids]

**width_from_pages —** *1–4 arguments* — `width_from_pages(value[, num_of_pages_for_max_width[, logarithmic_factor[, default_width]]])` — Calculates a Bookshelf spine width from 0 to 1 using page count, with optional scaling and fallback values. [#width-from-pages]


## Get values from metadata

**author_links —** *2 arguments* — `author_links(val_separator, pair_separator)` — Lists author names and links using val_separator within pairs and pair_separator between them. [#author-links]

**author_sorts —** *1 argument* — `author_sorts(val_separator)` — Joins the authors’ sort names using val_separator. [#author-sorts]

**booksize —** *0 arguments* — `booksize()` — Returns the book’s size field or '' if it has no formats. Requires the GUI. [#booksize]

**connected_device_name —** *1 argument* — `connected_device_name(storage_location_key)` — Returns the device name for the specified storage location or '' if disconnected. Requires the GUI. [#connected-device-name]

**connected_device_uuid —** *1 argument* — `connected_device_uuid(storage_location_key)` — Returns the device UUID for the specified storage location or '' if disconnected. Requires the GUI. [#connected-device-uuid]

**current_library_name —** *0 arguments* — `current_library_name()` — Returns the final folder name in the current library path. [#current-library-name]

**current_library_path —** *0 arguments* — `current_library_path()` — Returns the full path to the current library. [#current-library-path]

**current_virtual_library_name —** *0 arguments* — `current_virtual_library_name()` — Returns the active virtual library name or '' if none is active. Requires the GUI. [#current-virtual-library-name]

**field —** *1 argument* — `field(lookup_name)` — Returns the formatted value of the field named by lookup_name. [#field]

**has_cover —** *0 arguments* — `has_cover()` — Returns 'Yes' if the book has a cover, otherwise ''. [#has-cover]

**is_marked —** *0 arguments* — `is_marked()` — Returns 'true' or a comma-separated list of named marks, or '' for an unmarked book. Requires the GUI. [#is-marked]

**language_codes —** *1 argument* — `language_codes(lang_strings)` — Converts a list of language names to language codes. [#language-codes]

**language_strings —** *2 arguments* — `language_strings(value, localize)` — Converts language codes to English names when localize is 0, otherwise to names in the current locale. [#language-strings]

**ondevice —** *0 arguments* — `ondevice()` — Returns 'Yes' if the book is on the device, otherwise ''. Requires the GUI. [#ondevice]

**raw_field —** *1–2 arguments* — `raw_field(lookup_name[, optional_default])` — Returns the unformatted field value, using optional_default if supplied and the field is undefined. [#raw-field]

**raw_list —** *2 arguments* — `raw_list(lookup_name, separator)` — Joins the field’s list items using separator without sorting or formatting them. [#raw-list]

**series_sort —** *0 arguments* — `series_sort()` — Returns the series sort value. [#series-sort]

**user_categories —** *0 arguments* — `user_categories()` — Lists the user categories containing the book, separated by commas. Requires the GUI. [#user-categories]

**virtual_libraries —** *0 arguments* — `virtual_libraries()` — Lists the virtual libraries containing the book, separated by commas. Requires the GUI. [#virtual-libraries]


## Iterate over values

**first_non_empty —** *1–infinite arguments* — `first_non_empty(value[, value]*)` — Returns the first non-empty argument or '' if all are empty. [#first-non-empty]

**lookup —** *2, 4, 6, … or 3 arguments* — `lookup(value, [pattern, key,]* else_key)` or `lookup(value, key_if_set, key_if_empty)` — Returns the first matching regex’s field value or the fallback field’s value. The compatibility form tests whether value is non-empty. [#lookup]

**switch —** *4, 6, 8, … arguments* — `switch(value, [patternN, valueN,]+ else_value)` — Returns the result for the first matching regex or else_value if none match. [#switch]

**switch_if —** *3, 5, 7, … arguments* — `switch_if([test_expression, value_expression,]+ else_expression)` — Evaluates tests in order and returns the value expression for the first non-empty test, or else_expression if none succeeds. [#switch-if]


## List lookup

**identifier_in_list —** *2 or 4 arguments* — `identifier_in_list(val, id_name[, found_val, not_found_val])` — Finds an identifier by name and optional value regex, returning the full pair or ''. Supply both result arguments to override these outcomes. [#ff-identifier-in-list]

**list_contains —** *3, 5, 7, … arguments* — `list_contains(value, separator, [pattern, found_val,]* not_found_val)` — Returns the result for the first case-insensitive regex matching any item, or not_found_val if none match. [#list-contains]

**Aliases —** `in_list()`

**list_item —** *3 arguments* — `list_item(value, index, separator)` — Returns the item at a zero-based index or '' if absent. Negative indexes count from the end. [#list-item]

**select —** *2 arguments* — `select(value, key)` — Returns the first identifier value matching key in a comma-separated list of `id:value` pairs, or '' if absent. [#select]

**str_in_list —** *5, 7, 9, … arguments* — `str_in_list(value, separator, [string, found_val,]+ not_found_val)` — Compares items with literal strings or lists, ignoring case. Returns the first matching result or not_found_val. [#str-in-list]


## List manipulation

**list_count —** *2 arguments* — `list_count(value, separator)` — Counts non-empty items separated by separator. [#list-count]

**Aliases —** `count()`

**list_count_field —** *1 argument* — `list_count_field(lookup_name)` — Counts items directly in a multi-valued field. A single-valued field raises an error. [#list-count-field]

**list_count_matching —** *3 arguments* — `list_count_matching(value, pattern, separator)` — Counts list items matching a case-insensitive regex. [#list-count-matching]

**Aliases —** `count_matching()`

**list_difference —** *3 arguments* — `list_difference(list1, list2, separator)` — Removes items from list1 that occur in list2, ignoring case. [#list-difference]

**list_equals —** *6 arguments* — `list_equals(list1, sep1, list2, sep2, yes_val, no_val)` — Returns yes_val if both lists contain the same items regardless of case or order, otherwise no_val. [#list-equals]

**list_intersection —** *3 arguments* — `list_intersection(list1, list2, separator)` — Keeps items from list1 that also occur in list2, ignoring case. [#list-intersection]

**list_join —** *3, 5, 7, … arguments* — `list_join(with_separator, list1, separator1[, list2, separator2]*)` — Combines lists using their own separators and joins the result using `with_separator`. Keeps the first position and last spelling of duplicates. [#list-join]

**list_re —** *4 arguments* — `list_re(src_list, separator, include_re, opt_replace)` — Filters items by regex and applies opt_replace to matches when non-empty. Pass '' to skip replacement. [#list-re]

**list_re_group —** *4–infinite arguments* — `list_re_group(src_list, separator, include_re, search_re[, template_for_group]*)` — Filters items by include_re and replaces search_re matches using templates for captured groups. [#list-re-group]

**list_remove_duplicates —** *2 arguments* — `list_remove_duplicates(list, separator)` — Removes duplicates case-insensitively, retaining the last spelling of each item. [#list-remove-duplicates]

**list_sort —** *3 arguments* — `list_sort(value, direction, separator)` — Sorts items case-insensitively, ascending for direction 0 and descending otherwise. [#list-sort]

**list_split —** *3 arguments* — `list_split(list_val, sep, id_prefix)` — Splits the list into numbered local variables starting at `id_prefix_0` and returns the last item. [#list-split]

**list_union —** *3 arguments* — `list_union(list1, list2, separator)` — Merges two lists, ignoring case when removing duplicates and preferring the spelling in list1. [#list-union]

**Aliases —** `merge_lists()`

**range —** *1–4 arguments* — `range([start,] stop[, step[, limit]])` — Generates integers toward but excluding stop, starting at 0 with step 1 by default. Exceeding limit (default 1000) raises an error. [#range]

**subitems —** *3 arguments* — `subitems(value, start_index, end_index)` — Extracts a slice of the dot-separated components of each hierarchical item and removes duplicates. An end index of 0 includes the remainder. [#subitems]

**sublist —** *4 arguments* — `sublist(value, start_index, end_index, separator)` — Returns items from start_index up to but excluding end_index. Negative indexes count from the end and an end index of 0 includes the remainder. [#sublist]


## Other

**arguments —** *1–infinite arguments* — `arguments(id[=expression][, id[=expression]]*)` — Binds stored template arguments by position, using defaults or '' for missing values. [#arguments]

**assign —** *2 arguments* — `assign(id, value)` — Sets the named variable to value and returns it. Prefer the `=` operator. [#assign]

**globals —** *1–infinite arguments* — `globals(id[=expression][, id[=expression]]*)` — Loads global variables into local variables, using supplied defaults for missing values. [#globals]

**is_dark_mode —** *0 arguments* — `is_dark_mode()` — Returns '1' in dark mode and '' otherwise. [#is-dark-mode]

**print —** *1–infinite arguments* — `print(a[, b]*)` — Writes the arguments to standard output and returns the first argument. [#print]

**set_globals —** *1–infinite arguments* — `set_globals(id[=expression][, id[=expression]]*)` — Stores each named variable globally, using its assigned expression if supplied. [#set-globals]


## Recursion

**eval —** *1 argument* — `eval(string)` — Evaluates a string using the current local variables. [#eval]

**template —** *1 argument* — `template(x)` — Evaluates a template in a separate context without sharing local variables. [#template]


## Relational

**cmp —** *5 arguments* — `cmp(value, y, lt, eq, gt)` — Compares two numbers and returns lt, eq or gt according to their relative values. [#cmp]

**first_matching_cmp —** *2, 4, 6, … arguments* — `first_matching_cmp(val, [cmp, result,]* else_result)` — Returns the result for the first threshold greater than val, or else_result if none is greater. [#first-matching-cmp]

**strcmp —** *5 arguments* — `strcmp(x, y, lt, eq, gt)` — Compares text ignoring case and returns lt, eq or gt according to lexical order. [#strcmp]

**strcmpcase —** *5 arguments* — `strcmpcase(x, y, lt, eq, gt)` — Compares text respecting case and returns lt, eq or gt according to lexical order. [#strcmpcase]


## String manipulation

**character —** *1 argument* — `character(character_name)` — Returns the character named by `newline`, `return`, `tab` or `backslash`. [#character]

**check_yes_no —** *4 arguments* — `check_yes_no(field_name, is_undefined, is_false, is_true)` — Returns 'Yes' if the yes/no field matches any state enabled by a 1 flag, otherwise ''. [#check-yes-no]

**contains —** *4 arguments* — `contains(value, pattern, text_if_match, text_if_not_match)` — Returns text_if_match for a case-insensitive regex match and text_if_not_match otherwise. [#contains]

**field_exists —** *1 argument* — `field_exists(lookup_name)` — Returns '1' if the lookup name identifies an existing field, otherwise ''. [#field-exists]

**ifempty —** *2 arguments* — `ifempty(value, text_if_empty)` — Returns value when non-empty, otherwise text_if_empty. [#ifempty]

**re —** *3 arguments* — `re(value, pattern, replacement)` — Replaces case-insensitive regex matches in the value using the replacement string. [#re]

**re_group —** *2–infinite arguments* — `re_group(value, pattern[, template_for_group]*)` — Replaces each regex match with the concatenated results of the capture group templates. Groups without a template retain their text. [#re-group]

**shorten —** *4 arguments* — `shorten(value, left_chars, middle_text, right_chars)` — Shortens long text by keeping the specified number of characters at each end and inserting middle_text between them. [#shorten]

**strcat —** *1–infinite arguments* — `strcat(a[, b]*)` — Concatenates the arguments. Prefer `&` for ordinary joins. [#strcat]

**strcat_max —** *2, 4, 6, … arguments* — `strcat_max(max, string1[, prefix2, string2]*)` — Starts with string1 and appends prefix and string pairs until the next pair would exceed max characters. [#strcat-max]

**strlen —** *1 argument* — `strlen(value)` — Returns the number of characters in the value. [#strlen]

**substr —** *3 arguments* — `substr(value, start, end)` — Returns characters from start up to but excluding end. Negative indexes count from the right and end 0 includes the remainder. [#substr]

**swap_around_articles —** *2 arguments* — `swap_around_articles(value, separator)` — Moves leading articles to the end of each item after a semicolon. Pass '' as separator for a single value. [#swap-around-articles]

**swap_around_comma —** *1 argument* — `swap_around_comma(value)` — Converts `B, A` to `A B`. [#swap-around-comma]

**test —** *3 arguments* — `test(value, text_if_not_empty, text_if_empty)` — Returns text_if_not_empty for a non-empty value and text_if_empty otherwise. [#test]

**transliterate —** *1 argument* — `transliterate(value)` — Approximates the pronunciation of the text using Latin characters. [#transliterate]


## URL functions

**encode_for_url —** *2 arguments* — `encode_for_url(value, use_plus)` — URL-encodes the value, representing spaces as `+` for use_plus 0 or `%20` for 1. [#encode-for-url]

**make_url —** *3, 5, 7, … arguments* — `make_url(path, [query_name, query_value]+)` — Builds a URL from a path and one or more query pairs, encoding spaces in values as `+`. [#make-url]

**make_url_extended —** *4 or 5, 7, 9, … arguments* — `make_url_extended(scheme, authority, path, query_string)` or `make_url_extended(scheme, authority, path, [query_name, query_value]+)` — Builds a URL from its components and either a complete query string or one or more query pairs. An empty query string omits the query. [#make-url-extended]

**query_string —** *3, 6, 9, … arguments* — `query_string([query_name, query_value, how_to_encode]+)` — Builds a query from triples. Mode 0 encodes spaces as `+`, mode 1 uses `%20` and mode 2 leaves values unencoded. [#query-string]

**to_hex —** *1 argument* — `to_hex(val)` — Converts the value to hexadecimal. [#to-hex]

**urls_from_identifiers —** *2 arguments* — `urls_from_identifiers(identifiers, sort_results)` — Builds a comma-separated list of HTML links from identifiers, sorting by identifier name unless sort_results is 0. [#urls-from-identifiers]
