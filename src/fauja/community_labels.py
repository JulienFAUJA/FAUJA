# SPDX-License-Identifier: MPL-2.0
"""Installation, first steps and local console messages."""
from IDE.i18n import label_table

MESSAGES = label_table("community.")


def message(language, key, **values):
    choices = MESSAGES[key]
    return choices.get(language, choices["EN"]).format(**values)
