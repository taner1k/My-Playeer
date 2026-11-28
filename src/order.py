import random

_current_mode: str = "sequence"


def set_mode(mode: str) -> None:
    """Устанавливает режим воспроизведения: 'sequence', 'shuffle' или 'repeat'."""
    global _current_mode
    _current_mode = mode if mode else "sequence"


def get_next_index(current_index: int, total_tracks: int) -> int:
    """Возвращает индекс следующего трека (1..total_tracks) с учетом текущего режима."""
    if total_tracks <= 0:
        return 0
    if current_index < 1 or current_index > total_tracks:
        return 1
    if _current_mode == "repeat":
        return current_index
    return (current_index % total_tracks) + 1


def get_prev_index(current_index: int, total_tracks: int) -> int:
    """Возвращает индекс предыдущего трека (1..total_tracks) с учетом текущего режима."""
    if total_tracks <= 0:
        return 0
    if current_index < 1 or current_index > total_tracks:
        return 1
    if _current_mode == "repeat":
        return current_index
    return ((current_index - 2) % total_tracks) + 1


def shuffle_queue(total_tracks: int) -> list[int]:
    """Возвращает перемешанный список индексов треков (1..total_tracks)."""
    if total_tracks <= 0:
        return []
    indices = list(range(1, total_tracks + 1))
    random.shuffle(indices)
    return indices