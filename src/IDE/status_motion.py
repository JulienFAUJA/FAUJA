# SPDX-License-Identifier: MPL-2.0
"""Transition finie du statut, sans minuterie décorative au repos."""
from PySide6.QtCore import QEvent, QObject, QTimer
from PySide6.QtWidgets import QGraphicsOpacityEffect
from fhud.ui.motion import MotionSequence


class StatusMotion(QObject):
    def __init__(self, widget, policy):
        super().__init__(widget)
        self.widget = widget
        self.policy = policy
        self.effect = None
        if widget.graphicsEffect() is None:
            self.effect = QGraphicsOpacityEffect(widget)
            self.effect.setOpacity(1.0)
            widget.setGraphicsEffect(self.effect)
        self.sequence = MotionSequence(self, policy=policy).animate('opacity', 1., duration=160)
        self.deadline = QTimer(self)
        self.deadline.setSingleShot(True)
        self.deadline.setInterval(250)
        self.deadline.timeout.connect(self.finish)
        self.sequence.finished.connect(self.deadline.stop)
        self.sequence.cancelled.connect(self.deadline.stop)
        widget.installEventFilter(self)

    @property
    def opacity(self):
        return self.effect.opacity() if self.effect is not None else 1.

    @opacity.setter
    def opacity(self, value):
        if self.effect is not None:
            self.effect.setOpacity(value)

    def pulse(self):
        self.deadline.stop()
        self.sequence.cancel()
        self.opacity = 1.
        if self.effect is not None and self.widget.isVisible() and self.policy.effective:
            self.opacity = .55
            self.sequence.start()
            self.deadline.start()

    def finish(self):
        """Rétablit le contraste même si l'horloge d'animation est retardée."""
        self.deadline.stop()
        self.sequence.finish()
        self.opacity = 1.

    def eventFilter(self, watched, event):
        if event.type() in (QEvent.Type.Hide, QEvent.Type.Close):
            self.deadline.stop()
            self.sequence.cancel()
            self.opacity = 1.
        return super().eventFilter(watched, event)
