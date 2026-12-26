# SPDX-License-Identifier: MPL-2.0
"""Labels shared by the module dialogs and installation resources."""
from .i18n import Translations, label_table

LABELS = label_table("module.")


def label(language, key):
    if isinstance(language, Translations):
        return language.setup("module." + key)
    translations = LABELS[key]
    return translations.get(language, translations["EN"])
