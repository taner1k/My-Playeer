try:
    from pygame import mixer
    _PYGAME_AVAILABLE = True
except ImportError:
    mixer = None
    _PYGAME_AVAILABLE = False

_is_initialized = False
_volume_level = 70

def _ensure_mixer() -> None:
    global _is_initialized
    if _PYGAME_AVAILABLE and not _is_initialized:
        mixer.init()
        _is_initialized = True

def play_file(file_path: str) -> None:
    """Запускает воспроизведение аудиофайла."""
    _ensure_mixer()
    if _PYGAME_AVAILABLE:
        mixer.music.load(file_path)
        mixer.music.set_volume(_volume_level / 100.0)
        mixer.music.play()

def pause() -> None:
    """Ставит воспроизведение на паузу."""
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.pause()

def stop() -> None:
    """Останавливает воспроизведение."""
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.stop()

def set_volume(level: int) -> None:
    """Устанавливает громкость в диапазоне от 0 до 100."""
    global _volume_level
    clamped = max(0, min(100, int(level)))
    _volume_level = clamped
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.set_volume(_volume_level / 100.0)