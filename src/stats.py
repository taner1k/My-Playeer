_play_counts: dict[str, int] = {}

def log_play(track_id: str) -> None:
    """Фиксирует прослушивание трека по его track_id."""
    if not track_id:
        return
    _play_counts[track_id] = _play_counts.get(track_id, 0) + 1

def get_top_tracks() -> list[dict[str, object]]:
    """Возвращает список самых популярных треков, отсортированный по числу прослушиваний."""
    sorted_items = sorted(_play_counts.items(), key=lambda item: item[1], reverse=True)
    return [
        {"track_id": track_id, "plays": count}
        for track_id, count in sorted_items
    ]