Check that one integer is at least a stated lower bound.

[![Checks](https://github.com/bde-labs/k8s-minimum-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/k8s-minimum-check/actions/workflows/checks.yml)

Python 3.9+ · Zero dependencies · MIT

## Quickstart

```sh
uvx --from git+https://github.com/bde-labs/k8s-minimum-check k8s-minimum-check samples/equal-zero.txt
pipx install git+https://github.com/bde-labs/k8s-minimum-check
python3 -B -m k8s_minimum_check samples/equal-zero.txt
```

The equal-zero sample prints `ok`. Running the command on `samples/below-one.txt` prints `must be greater than or equal to 1`.

## What it checks

A file contains a value and a lower bound, separated by one ASCII space. Both are canonical decimal integers from -9223372036854775808 through 18446744073709551615. The value may instead be `absent`, which always passes when the bound is valid. One optional trailing LF or CRLF is accepted. Files over 256 bytes or invalid records print `bad-line`.

A read file exits 0. Invalid command arguments exit 2; an unreadable path exits 1.

## Scope and non-goals

This offline command checks one record and one lower bound. It does not read standard input or check upper bounds, quantities, durations, or updates.

## Contributing

Issues, fixtures, and pull requests are welcome. Run `bash check` to run the tests.
