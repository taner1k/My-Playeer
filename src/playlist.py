import random
from pathlib import Path

_tracks: list[dict[str, object]] = []
_mode: str = "sequence"

def _rebuild_indices() -> None:
    """Обновляет индексы треков в списке, начиная с 1."""
    for idx, track in enumerate(_tracks, start=1):
        track["index"] = idx

def add_track(file_path: str) -> bool:
    """Добавляет трек в плейлист. Возвращает True при успехе, иначе False."""
    if not file_path or not isinstance(file_path, str):
        return False
    if any(track["file_path"] == file_path for track in _tracks):
        return False

    path_obj = Path(file_path)
    base_id = path_obj.stem
    track_id = base_id
    existing_ids = {str(track["id"]) for track in _tracks}
    suffix = 2
    while track_id in existing_ids:
        track_id = f"{base_id}_{suffix}"
        suffix += 1

    _tracks.append({
        "index": len(_tracks) + 1,
        "id": track_id,
        "title": path_obj.stem,
        "artist": "Unknown Artist",
        "file_path": file_path,
    })
    return True

def remove_track(index: int) -> bool:
    """Удаляет трек по индексу (начиная с 1). Возвращает True при успехе, иначе False."""
    if 1 <= index <= len(_tracks):
        _tracks.pop(index - 1)
        _rebuild_indices()
        return True
    return False

def get_track_by_index(index: int) -> dict[str, object]:
    """Возвращает словарь с данными трека по индексу (начиная с 1)."""
    if 1 <= index <= len(_tracks):
        return dict(_tracks[index - 1])
    return {}

def set_order_mode(mode: str) -> None:
    """Задаёт порядок воспроизведения: по умолчанию 'sequence', также 'shuffle' или 'repeat'."""
    global _mode
    _mode = mode if mode else "sequence"

def shuffle_tracks() -> list[dict[str, object]]:
    """Перемешивает список треков и перенумеровывает позиции с 1."""
    random.shuffle(_tracks)
    _rebuild_indices()
    return [dict(track) for track in _tracks]

def get_next_track_index(current_index: int) -> int:
    """Возвращает следующий индекс трека (от 1 до N) с учётом режима."""
    total = len(_tracks)
    if total == 0:
        return 0
    if current_index < 1 or current_index > total:
        return 1
    if _mode == "repeat":
        return current_index
    return (current_index % total) + 1

def get_prev_track_index(current_index: int) -> int:
    """Возвращает предыдущий индекс трека (от 1 до N) с учётом режима."""
    total = len(_tracks)
    if total == 0:
        return 0
    if current_index < 1 or current_index > total:
        return 1
    if _mode == "repeat":
        return current_index
    return ((current_index - 2) % total) + 1