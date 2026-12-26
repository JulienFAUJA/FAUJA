# SPDX-License-Identifier: MPL-2.0
"""Cumulative media snapshots over SoftHUB's existing per-job progress channel."""
import json
from pathlib import Path


def snapshot(response):
    """Read both native job fields and JSON progress sent by an SDK worker."""
    if 'partial_media_paths' in response:
        return response
    message = response.get('message')
    if not isinstance(message, str) or not message.startswith('{'):
        return {}
    try:
        data = json.loads(message)
    except ValueError:
        return {}
    return data if isinstance(data, dict) else {}


class GalleryProgress:
    """Deliver only new paths and changed counters, even after skipped polls."""
    def __init__(self, receive):
        self.receive = receive
        self.seen = set()
        self.counts = None
        self.sequence = None

    def update(self, response):
        data = snapshot(response)
        paths = data.get('partial_media_paths')
        if not isinstance(paths, list):
            return
        sequence = data.get('sequence')
        if sequence != self.sequence:
            self.sequence = sequence
            self.seen.clear()
            self.counts = None
        done, total = data.get('processed', 0), data.get('total', 0)
        if type(done) is not int or type(total) is not int or not 0 <= done <= total:
            return
        added = []
        for raw in paths:
            if isinstance(raw, str) and raw:
                path = Path(raw)
                if path not in self.seen:
                    self.seen.add(path)
                    added.append(path)
        if added or self.counts != (done, total):
            self.counts = done, total
            self.receive(tuple(added), done, total)


def progress_text(done, total, found):
    if total is None:
        return f"Recensement · {done:,} images repérées".replace(",", " ")
    if not total:
        return "Préparation de la recherche…"
    return f"{done:,} / {total:,} fichiers analysés · {found:,} résultat(s)".replace(",", " ")


def worker_progress(context):
    """Keep the current search separate from any previous instruction in the job."""
    paths = []
    sequence = 0

    def publish(added, done, total):
        nonlocal sequence
        if not total and not added:
            sequence += 1
            paths.clear()
        paths.extend(map(str, added))
        context.report_progress(done * 100 / total if total else 0, json.dumps(
            dict(partial_media_paths=paths, processed=done, total=total, sequence=sequence),
            separators=(',', ':')))

    return publish
