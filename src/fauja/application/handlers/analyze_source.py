# SPDX-License-Identifier: MPL-2.0
def handle(context):
    from IDE.controller import analyze_from_editor
    analyze_from_editor(context.controller, context.window)
