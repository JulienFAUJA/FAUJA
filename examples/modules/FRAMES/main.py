# SPDX-License-Identifier: MPL-2.0
"""A local example with no dependencies or file access."""


def run(command, fields, base):
    return "[" + str(fields.get("TEXT", "")) + "]"
