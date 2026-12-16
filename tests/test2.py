import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src import order, playlist, program_logic, stats


class TestPlayerTogether(unittest.TestCase):
    def setUp(self) -> None:
        playlist._tracks.clear()
        program_logic.playlist._tracks.clear()
        stats._play_counts.clear()
        program_logic.stats._play_counts.clear()
        order.set_mode("sequence")
        program_logic.order.set_mode("sequence")
        program_logic._shuffled_queue = []
        program_logic._queue_pos = 0
        program_logic._mode = "sequence"
        program_logic._current_index = 1
        program_logic._has_started_playback = False
        self.played_calls: list[tuple[str, int]] = []

        def fake_play(path: str, loops: int = 0) -> None:
            self.played_calls.append((path, loops))

        self._patcher = patch.object(
            program_logic.audio_player, "play_file", new=fake_play
        )
        self._patcher.start()

    def tearDown(self) -> None:
        self._patcher.stop()

    def test_alphabetical_order_and_stats(self) -> None:
        program_logic.playlist.add_track("tracks/charlie.mp3")
        program_logic.playlist.add_track("tracks/alpha.mp3")
        program_logic.playlist.add_track("tracks/bravo.mp3")

        program_logic.play_current()
        self.assertEqual(self.played_calls[-1], ("tracks/alpha.mp3", 0))

        program_logic.next_track()
        self.assertEqual(self.played_calls[-1], ("tracks/bravo.mp3", 0))

        top = program_logic.stats.get_top_tracks()
        self.assertEqual(len(top), 2)
        self.assertTrue(all(item["plays"] == 1 for item in top))

    def test_repeat_mode_loops_minus_one(self) -> None:
        program_logic.playlist.add_track("tracks/alpha.mp3")
        program_logic.set_playback_mode("repeat")
        program_logic.play_current()
        self.assertEqual(self.played_calls[-1], ("tracks/alpha.mp3", -1))

    def test_repeat_mode_next_prev_stays_on_current(self) -> None:
        program_logic.playlist.add_track("tracks/charlie.mp3")
        program_logic.playlist.add_track("tracks/alpha.mp3")
        program_logic.playlist.add_track("tracks/bravo.mp3")
        program_logic.set_playback_mode("repeat")
        program_logic._current_index = 2  # bravo

        program_logic.next_track()
        self.assertEqual(program_logic._current_index, 2)
        self.assertEqual(self.played_calls[-1], ("tracks/bravo.mp3", -1))

        program_logic.prev_track()
        self.assertEqual(program_logic._current_index, 2)
        self.assertEqual(self.played_calls[-1], ("tracks/bravo.mp3", -1))

    def test_empty_playlist_does_not_crash(self) -> None:
        program_logic.play_current()
        program_logic.next_track()
        program_logic.prev_track()
        self.assertEqual(self.played_calls, [])


if __name__ == "__main__":
    unittest.main()
    print("Тест завершен")