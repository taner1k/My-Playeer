import sys
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src import audio_player, order, playlist, program_logic, stats

class TestPlayerTogether(unittest.TestCase):
    def setUp(self):
        playlist._tracks.clear()
        program_logic.playlist._tracks = playlist._tracks

        stats._play_counts.clear()
        program_logic.stats._play_counts = stats._play_counts

        order.set_mode("sequence")
        program_logic.order.set_mode("sequence")
        program_logic._shuffled_queue = []
        program_logic._queue_pos = 0
        program_logic._mode = "sequence"
        program_logic._current_index = 1
        self.played_files = []

        def fake_play(path):
            self.played_files.append(path)

        p1 = patch.object(audio_player, "play_file", side_effect=fake_play)
        p2 = patch.object(program_logic.audio_player, "play_file", side_effect=fake_play)
        p1.start()
        p2.start()
        self.addCleanup(p1.stop)
        self.addCleanup(p2.stop)

    def test_alphabetical_order_and_stats(self):
        playlist.add_track("tracks/charlie.mp3")
        playlist.add_track("tracks/alpha.mp3")
        playlist.add_track("tracks/bravo.mp3")

        # В алфавитном порядке: 1 -> alpha, 2 -> bravo, 3 -> charlie
        program_logic.play_current()
        self.assertEqual(self.played_files[-1], "tracks/alpha.mp3")

        program_logic.next_track()
        self.assertEqual(self.played_files[-1], "tracks/bravo.mp3")

        top = stats.get_top_tracks()
        self.assertEqual(len(top), 2)
        self.assertTrue(all(item["plays"] == 1 for item in top))

    def test_empty_playlist_does_not_crash(self):
        program_logic.play_current()
        program_logic.next_track()
        program_logic.prev_track()
        self.assertEqual(self.played_files, [])


if __name__ == "__main__":
    unittest.main()
print("Тест завершен")