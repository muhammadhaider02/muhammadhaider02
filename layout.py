"""Shared row geometry for the profile card.

A row renders as '. ' + key + ':' + ' ' + dots + ' ' + value, exactly 60 chars wide. The
stats block splits that span into two columns joined by ' | ', so L + R == ROW_WIDTH and the
'|' lands on column 35 of every stats row.

generate_svg.py lays the placeholders out from these numbers and today.py re-pads them
with live values from the same numbers, so the two can never disagree.
"""

ROW_WIDTH = 55  # key + dots + value; excludes '. ', ':' and the two spaces around the dots
L = 32          # left stats column
R = 23          # right stats column
assert L + R == ROW_WIDTH, 'columns must fill the row or the | separators drift'
# Chosen to balance the slack: at these widths the tightest field still gets a 7-dot run, so
# every value can grow several digits before anything has to be re-laid out.


def field_len(key, width, extra=0):
    """
    The `length` justify_format needs: the combined width of the dots run and the value.

    `extra` is the width of any literal text that shares the column after the value; it
    comes out of the dots run.
    """
    return width - len(key) - 3 - extra


def dots(key, value, width, extra=0):
    """The dots span for a field, including the single space on either side."""
    count = field_len(key, width, extra) - len(str(value))
    assert count >= 1, f'{key}: {value!r} overflows its {width}-char column by {1 - count}'
    return ' ' + '.' * count + ' '
