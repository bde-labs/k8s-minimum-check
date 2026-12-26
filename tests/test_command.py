import io
import subprocess
import sys
import unittest
from unittest.mock import patch

from k8s_minimum_check.cli import main, read_record


class CommandTests(unittest.TestCase):
    def command(self, *args, module="k8s_minimum_check"):
        result = subprocess.run([sys.executable, "-B", "-m", module, *args], capture_output=True, check=False)
        return result.stdout, result.stderr, result.returncode

    def assert_file(self, path, expected, module="k8s_minimum_check"):
        self.assertEqual(self.command(path, module=module), ((expected + "\n").encode(), b"", 0))

    def assert_memory(self, data, expected):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch("sys.argv", ["k8s-minimum-check", "memory"]), patch("builtins.open", return_value=io.BytesIO(data)), patch("sys.stdout", stdout), patch("sys.stderr", stderr):
            code = main()
        self.assertEqual((stdout.getvalue().encode(), stderr.getvalue().encode(), code), ((expected + "\n").encode(), b"", 0))

    def test_equal_zero(self):
        self.assert_file('samples/equal-zero.txt', 'ok')

    def test_below_one(self):
        self.assert_file('samples/below-one.txt', 'must be greater than or equal to 1')

    def test_equal_one(self):
        self.assert_file('tests/fixtures/equal-one.txt', 'ok')

    def test_below_two(self):
        self.assert_file('tests/fixtures/below-two.txt', 'must be greater than or equal to 2')

    def test_above(self):
        self.assert_file('tests/fixtures/above.txt', 'ok')

    def test_above_zero(self):
        self.assert_file('tests/fixtures/above-zero.txt', 'ok')

    def test_neg_equal(self):
        self.assert_file('tests/fixtures/neg-equal.txt', 'ok')

    def test_neg_below(self):
        self.assert_file('tests/fixtures/neg-below.txt', 'must be greater than or equal to -1')

    def test_absent(self):
        self.assert_file('tests/fixtures/absent.txt', 'ok')

    def test_absent_zero_bound(self):
        self.assert_file('tests/fixtures/absent-zero-bound.txt', 'ok')

    def test_absent_uint_max(self):
        self.assert_file('tests/fixtures/absent-uint-max.txt', 'ok')

    def test_numeric_above(self):
        self.assert_file('tests/fixtures/numeric-above.txt', 'ok')

    def test_numeric_below(self):
        self.assert_file('tests/fixtures/numeric-below.txt', 'must be greater than or equal to 10')

    def test_uint_max_ok(self):
        self.assert_file('tests/fixtures/uint-max-ok.txt', 'ok')

    def test_uint_max_down(self):
        self.assert_file('tests/fixtures/uint-max-down.txt', 'must be greater than or equal to 18446744073709551615')

    def test_uint_equal(self):
        self.assert_file('tests/fixtures/uint-equal.txt', 'ok')

    def test_from_int64_min(self):
        self.assert_file('tests/fixtures/from-int64-min.txt', 'ok')

    def test_to_int64_min(self):
        self.assert_file('tests/fixtures/to-int64-min.txt', 'must be greater than or equal to 0')

    def test_int64_min_equal(self):
        self.assert_file('tests/fixtures/int64-min-equal.txt', 'ok')

    def test_uint_vs_negative(self):
        self.assert_file('tests/fixtures/uint-vs-negative.txt', 'ok')

    def test_negative_vs_uint(self):
        self.assert_file('tests/fixtures/negative-vs-uint.txt', 'must be greater than or equal to 18446744073709551615')

    def test_over_uint(self):
        self.assert_file('tests/fixtures/over-uint.txt', 'bad-line')

    def test_under_int64(self):
        self.assert_file('tests/fixtures/under-int64.txt', 'bad-line')

    def test_bound_over_uint(self):
        self.assert_file('tests/fixtures/bound-over-uint.txt', 'bad-line')

    def test_bound_under_int64(self):
        self.assert_file('tests/fixtures/bound-under-int64.txt', 'bad-line')

    def test_twenty_one_digits(self):
        self.assert_file('tests/fixtures/twenty-one-digits.txt', 'bad-line')

    def test_four_thousand_digits(self):
        self.assert_file('tests/fixtures/four-thousand-digits.txt', 'bad-line')

    def test_leading_zero(self):
        self.assert_file('tests/fixtures/leading-zero.txt', 'bad-line')

    def test_negative_zero(self):
        self.assert_file('tests/fixtures/negative-zero.txt', 'bad-line')

    def test_plus_sign(self):
        self.assert_file('tests/fixtures/plus-sign.txt', 'bad-line')

    def test_decimal_point(self):
        self.assert_file('tests/fixtures/decimal-point.txt', 'bad-line')

    def test_underscore(self):
        self.assert_file('tests/fixtures/underscore.txt', 'bad-line')

    def test_hyphen_alone(self):
        self.assert_file('tests/fixtures/hyphen-alone.txt', 'bad-line')

    def test_bound_leading_zero(self):
        self.assert_file('tests/fixtures/bound-leading-zero.txt', 'bad-line')

    def test_absent_only(self):
        self.assert_file('tests/fixtures/absent-only.txt', 'bad-line')

    def test_bound_absent(self):
        self.assert_file('tests/fixtures/bound-absent.txt', 'bad-line')

    def test_both_absent(self):
        self.assert_file('tests/fixtures/both-absent.txt', 'bad-line')

    def test_absent_bad_bound(self):
        self.assert_file('tests/fixtures/absent-bad-bound.txt', 'bad-line')

    def test_unknown_word(self):
        self.assert_file('tests/fixtures/unknown-word.txt', 'bad-line')

    def test_uppercase_absent(self):
        self.assert_file('tests/fixtures/uppercase-absent.txt', 'bad-line')

    def test_one_token(self):
        self.assert_file('tests/fixtures/one-token.txt', 'bad-line')

    def test_three_tokens(self):
        self.assert_file('tests/fixtures/three-tokens.txt', 'bad-line')

    def test_leading_space(self):
        self.assert_file('tests/fixtures/leading-space.txt', 'bad-line')

    def test_trailing_space(self):
        self.assert_file('tests/fixtures/trailing-space.txt', 'bad-line')

    def test_double_space(self):
        self.assert_file('tests/fixtures/double-space.txt', 'bad-line')

    def test_bare_line(self):
        self.assert_file('tests/fixtures/bare-line.txt', 'ok')

    def test_second_lf(self):
        self.assert_file('tests/fixtures/second-lf.txt', 'bad-line')

    def test_embedded_lf(self):
        self.assert_file('tests/fixtures/embedded-lf.txt', 'bad-line')

    def test_exactly_256(self):
        self.assert_file('tests/fixtures/exactly-256.txt', 'bad-line')

    def test_over_256(self):
        self.assert_file('tests/fixtures/over-256.txt', 'bad-line')

    def test_empty(self):
        self.assert_file('tests/fixtures/empty.txt', 'bad-line')

    def test_lone_lf(self):
        self.assert_file('tests/fixtures/lone-lf.txt', 'bad-line')

    def test_non_ascii_digit(self):
        self.assert_memory((chr(0x661) + " 0\n").encode(), 'bad-line')

    def test_tab(self):
        self.assert_memory(("0" + chr(9) + "0\n").encode(), 'bad-line')

    def test_vertical_tab(self):
        self.assert_memory(("0" + chr(11) + "0\n").encode(), 'bad-line')

    def test_form_feed(self):
        self.assert_memory(("0" + chr(12) + "0\n").encode(), 'bad-line')

    def test_crlf(self):
        self.assert_memory(("0 1" + chr(13) + chr(10)).encode(), 'must be greater than or equal to 1')

    def test_lone_cr(self):
        self.assert_memory(("0 1" + chr(13)).encode(), 'bad-line')

    def test_nul(self):
        self.assert_memory(("0 0" + chr(0) + chr(10)).encode(), 'bad-line')

    def test_nbsp(self):
        self.assert_memory(("0" + chr(0xa0) + "0\n").encode(), 'bad-line')

    def test_stderr_empty(self):
        for path, expected in [("samples/equal-zero.txt", "ok"), ("samples/below-one.txt", "must be greater than or equal to 1"), ("tests/fixtures/one-token.txt", "bad-line")]:
            with self.subTest(path=path):
                self.assert_file(path, expected)

    def test_sentence_bound_only(self):
        self.assert_file("samples/below-one.txt", "must be greater than or equal to 1")

    def test_usage_zero_args(self):
        self.assertEqual(self.command(), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_extra_arg(self):
        self.assertEqual(self.command('samples/equal-zero.txt', 'extra'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_help(self):
        self.assertEqual(self.command('--help'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_version(self):
        self.assertEqual(self.command('--version'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_short_h(self):
        self.assertEqual(self.command('-h'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_double_dash(self):
        self.assertEqual(self.command('--'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_usage_newline_flag(self):
        self.assertEqual(self.command('--bad\nflag'), (b"", b"usage: k8s-minimum-check FILE\n", 2))

    def test_missing_path(self):
        self.assertEqual(self.command('tests/fixtures/missing-does-not-exist.txt'), (b"", b"unreadable\n", 1))

    def test_directory(self):
        self.assertEqual(self.command('tests/fixtures'), (b"", b"unreadable\n", 1))

    def test_module_main(self):
        self.assert_file("samples/equal-zero.txt", "ok")

    def test_cli_module(self):
        self.assert_file("samples/below-one.txt", "must be greater than or equal to 1", module="k8s_minimum_check.cli")

    def test_sample_clean(self):
        self.assert_file("samples/equal-zero.txt", "ok")

    def test_sample_below(self):
        self.assert_file("samples/below-one.txt", "must be greater than or equal to 1")
