# SPDX-License-Identifier: MPL-2.0
"""Hand a result selection from the interface to a running script."""

from concurrent.futures import Future, TimeoutError

from FaujaLang import ExecutionCancelled
from FaujaLang.result_presentation import latest_file_result


def wait_for_active_result(preview, notify, cancel_event, *, previous_selection=None):
    """Wait on the script worker, leaving the interface available for selection."""
    content = latest_file_result(preview)
    if previous_selection is not None and (
            content is None or previous_selection == content.path or previous_selection in content.paths):
        return active_result_fields(previous_selection)
    selection = Future()
    notify(content, selection)
    while not cancel_event.is_set():
        try:
            path = selection.result(timeout=0.1)
        except TimeoutError:
            continue
        if cancel_event.is_set():
            break
        return active_result_fields(path)
    raise ExecutionCancelled("Exécution annulée")


def active_result_fields(path):
    from .result_metadata import selected_file_fields

    if not path.is_file():
        raise OSError(f"Le résultat sélectionné n’est plus disponible : {path}")
    return selected_file_fields(path)
