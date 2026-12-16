import sys
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parent)
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

import audio_player
import order
import playlist
import stats

_current_index: int = 1
_shuffled_queue: list[int] = []
_queue_pos: int = 0
_mode: str = "sequence"
_has_started_playback: bool = False

def _get_ordered_tracks() -> list[dict[str, object]]:
    """Возвращает треки в алфавитном порядке, где 1-я позиция имеет индекс 1, 2-я — 2 и т.д."""
    sorted_tracks = sorted(
        playlist._tracks,
        key=lambda track: (
            track.get("title", track.get("file_path", "")).lower(),
            track.get("file_path", "").lower(),
        ),
    )
    ordered: list[dict[str, object]] = []
    for idx, track in enumerate(sorted_tracks, start=1):
        item = dict(track)
        item["index"] = idx
        ordered.append(item)
    return ordered

def set_playback_mode(mode: str) -> None:
    """Устанавливает режим воспроизведения и при необходимости формирует очередь."""
    global _mode, _shuffled_queue, _queue_pos
    order.set_mode(mode)
    _mode = mode if mode else "sequence"
    ordered = _get_ordered_tracks()
    total = len(ordered)
    if _mode == "shuffle" and total > 0:
        _shuffled_queue = order.shuffle_queue(total)
        _queue_pos = _shuffled_queue.index(_current_index) if _current_index in _shuffled_queue else 0
    else:
        _shuffled_queue = []
        _queue_pos = 0

def play_current() -> None:
    """Запускает трек на текущей позиции (начиная с индекса 1) и пишет в статистику."""
    global _current_index, _has_started_playback
    ordered = _get_ordered_tracks()
    if not ordered:
        return
    if _current_index < 1 or _current_index > len(ordered):
        _current_index = 1
    track = ordered[_current_index - 1]
    loops = -1 if _mode == "repeat" else 0
    audio_player.play_file(str(track["file_path"]), loops=loops)
    _has_started_playback = True
    stats.log_play(str(track["id"]))

def sync_playback() -> None:
    """Если трек сам завершился в режиме sequence или shuffle, переводит на следующий."""
    global _has_started_playback
    if not _has_started_playback or _mode == "repeat":
        return
    ordered = _get_ordered_tracks()
    if not ordered:
        return
    if audio_player._PYGAME_AVAILABLE and audio_player._is_initialized and not audio_player.is_playing():
        _has_started_playback = False
        next_track()

def next_track() -> None:
    """Переключает на следующий трек и запускает его."""
    global _current_index, _queue_pos
    ordered = _get_ordered_tracks()
    total = len(ordered)
    if total == 0:
        return

    if _mode == "shuffle" and _shuffled_queue:
        _queue_pos = (_queue_pos + 1) % len(_shuffled_queue)
        _current_index = _shuffled_queue[_queue_pos]
    else:
        _current_index = order.get_next_index(_current_index, total)
    play_current()

def prev_track() -> None:
    """Переключает на предыдущий трек и запускает его."""
    global _current_index, _queue_pos
    ordered = _get_ordered_tracks()
    total = len(ordered)
    if total == 0:
        return

    if _mode == "shuffle" and _shuffled_queue:
        _queue_pos = (_queue_pos - 1) % len(_shuffled_queue)
        _current_index = _shuffled_queue[_queue_pos]
    else:
        _current_index = order.get_prev_index(_current_index, total)
    play_current()

def stop_playback() -> None:
    """Останавливает воспроизведение и сбрасывает флаг автоперехода."""
    global _has_started_playback
    _has_started_playback = False
    audio_player.stop()