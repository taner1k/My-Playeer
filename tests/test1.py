import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
    
from src import order, playlist, stats

playlist._tracks.clear()
stats._play_counts.clear()

assert playlist.add_track("music/b_track.mp3") is True
assert playlist.add_track("music/a_track.mp3") is True
assert playlist.add_track("music/a_track.mp3") is False  # дубликат

track_1 = playlist.get_track_by_index(1)
assert track_1["file_path"] == "music/b_track.mp3"

order.set_mode("sequence")
assert order.get_next_index(1, 3) == 2
assert order.get_prev_index(1, 3) == 3

order.set_mode("repeat")
assert order.get_next_index(2, 3) == 2

stats.log_play("a_track")
stats.log_play("a_track")
stats.log_play("b_track")
top = stats.get_top_tracks()
assert top[0] == {"track_id": "a_track", "plays": 2}

print("Изолированные проверки модулей прошли успешно!")