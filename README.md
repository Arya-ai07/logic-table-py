# Logic Table Py

Generate a truth table for a digital circuit using Python 3.8+ and the standard library. Each row shows one input combination. A 1 means the output is high.

## Try an XOR gate

Download [logic_table.py](logic_table.py) and run this command in the folder containing the file.

~~~sh
python3 logic_table.py 'A ^ B'
~~~

~~~text
A B | Output
0 0 | 0
0 1 | 1
1 0 | 1
1 1 | 0
~~~

The output is high when exactly one input is high.

## Model a four-switch lock

~~~sh
python3 logic_table.py 'A & ~B & C & ~D'
~~~

Only the row 1 0 1 0 unlocks this circuit. Change which inputs have a tilde to try a different combination.

Use ~ for NOT, & for AND, ^ for XOR and | for OR, in that order of precedence. Use parentheses to group gates. Inputs are case-sensitive Python identifiers and appear in alphabetical order. Expressions are limited to 10 inputs and 256 characters.

## Check the examples

Run `python3 -m doctest -v README.md` in the project folder.

~~~pycon
>>> from logic_table import truth_table
>>> print(truth_table('A ^ B'))
A B | Output
0 0 | 0
0 1 | 1
1 0 | 1
1 1 | 0
>>> truth_table('~(A & B)') == truth_table('~A | ~B')
True
>>> [row for row in truth_table('A & ~B & C & ~D').splitlines() if row.endswith('| 1')]
['1 0 1 0 | 1']

~~~

## License

[MIT](LICENSE)
