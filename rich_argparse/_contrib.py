# Source code: https://github.com/hamdanal/rich-argparse
# MIT license: Copyright (c) Ali Hamdan <ali.hamdan.dev@gmail.com>

# for internal use only
from __future__ import annotations

import rich_argparse._lazy_rich as r
from rich_argparse._argparse import RichHelpFormatter
from rich_argparse._common import rich_strip, rich_wrap


class ParagraphRichHelpFormatter(RichHelpFormatter):
    """Rich help message formatter which retains paragraph separation with spacing using `\\n\\n`."""

    def _rich_split_lines(self, text: r.Text, width: int) -> r.Lines:
        pass

    def _rich_fill_text(self, text: r.Text, width: int, indent: r.Text) -> r.Text:
        pass


class ExtendedParagraphRichHelpFormatter(RichHelpFormatter):
    """Rich help message formatter which retains paragraph separation without spacing using `\\n\\n` and
    paragraph spacing using `\\n\\n\\n`."""

    def _rich_split_lines(self, text: r.Text, width: int) -> r.Lines:
        pass

    def _rich_fill_text(self, text: r.Text, width: int, indent: r.Text) -> r.Text:
        pass
