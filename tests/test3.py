import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src import order, playlist, program_logic, stats


class TestPlayerIntegration(unittest.TestCase):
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
        self.played_files: list[str] = []

        def fake_play(path: str, loops: int = 0) -> None:
            self.played_files.append(path)

        self._patcher = patch.object(
            program_logic.audio_player, "play_file", new=fake_play
        )
        self._patcher.start()

    def tearDown(self) -> None:
        self._patcher.stop()

    def test_sample(self) -> None:
        added = program_logic.playlist.add_track("music/alpha.mp3")
        self.assertTrue(added)

        program_logic.play_current()
        self.assertEqual(self.played_files, ["music/alpha.mp3"])

    def test_same_filename_unique_ids_and_stats(self) -> None:
        self.assertTrue(program_logic.playlist.add_track("music/alpha.mp3"))
        self.assertTrue(program_logic.playlist.add_track("other/alpha.mp3"))
        tracks = program_logic.playlist._tracks
        self.assertEqual([track["id"] for track in tracks], ["alpha", "alpha_2"])
        self.assertEqual([track["title"] for track in tracks], ["alpha", "alpha"])

        program_logic.play_current()
        program_logic.next_track()
        self.assertEqual(self.played_files, ["music/alpha.mp3", "other/alpha.mp3"])
        self.assertEqual(
            program_logic.stats.get_top_tracks(),
            [
                {"track_id": "alpha", "plays": 1},
                {"track_id": "alpha_2", "plays": 1},
            ],
        )


if __name__ == "__main__":
    unittest.main()