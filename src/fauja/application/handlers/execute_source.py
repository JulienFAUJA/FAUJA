# SPDX-License-Identifier: MPL-2.0
def handle(context):
    from IDE.controller import execute_from_editor
    execute_from_editor(context.controller, context.window)
