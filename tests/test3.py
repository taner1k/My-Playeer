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


if __name__ == "__main__":
    unittest.main()