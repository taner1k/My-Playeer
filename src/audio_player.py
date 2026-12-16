import gc
import io
import sys

try:
    from pygame import mixer
    _PYGAME_AVAILABLE = True
except ImportError:
    mixer = None
    _PYGAME_AVAILABLE = False

_is_initialized = False
_is_paused = False
_volume_level = 30
_volume_source = "default"

def _detect_system_volume() -> int | None:
    """Пытается получить текущую громкость устройства в диапазоне 0..100."""
    devices = None
    com_device = None
    interface = None
    volume = None
    old_stderr = sys.stderr
    sys.stderr = io.StringIO()
    try:
        from ctypes import POINTER, cast
        from comtypes import CLSCTX_ALL
        from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

        devices = AudioUtilities.GetSpeakers()
        com_device = getattr(devices, "_dev", devices)
        interface = com_device.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        scalar = volume.GetMasterVolumeLevelScalar()
        return max(0, min(100, round(scalar * 100)))
    except Exception:
        return None
    finally:
        for obj in (volume, interface):
            if obj is not None:
                try:
                    obj.Release()
                except Exception:
                    pass
        volume = None
        interface = None
        com_device = None
        devices = None
        gc.collect()
        sys.stderr = old_stderr

def _apply_volume_to_mixer() -> None:
    """Применяет текущий _volume_level к микшеру pygame, если он инициализирован."""
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.set_volume(_volume_level / 100.0)

def _sync_system_volume(force: bool = False) -> None:
    """Синхронизирует _volume_level с громкостью устройства, если не задано вручную."""
    global _volume_level, _volume_source
    if not force and _volume_source == "manual":
        return

    detected = _detect_system_volume()
    if detected is not None:
        _volume_level = detected
        _volume_source = "device"
        _apply_volume_to_mixer()
    elif _volume_source != "manual":
        _volume_source = "default"

def _ensure_mixer() -> None:
    """Инициализирует микшер и синхронизирует громкость с устройством."""
    global _is_initialized
    if _PYGAME_AVAILABLE and not _is_initialized:
        mixer.init()
        _is_initialized = True
        _sync_system_volume(force=True)
    else:
        _sync_system_volume()

def is_playing() -> bool:
    """Возвращает True, если музыка сейчас играет или стоит на паузе."""
    if not (_PYGAME_AVAILABLE and _is_initialized):
        return False
    if _is_paused:
        return True
    return bool(mixer.music.get_busy())

def play_file(file_path: str, loops: int = 0) -> None:
    """Запускает воспроизведение аудиофайла (loops=-1 для бесконечного повтора)."""
    global _is_paused
    if not file_path or not isinstance(file_path, str):
        raise ValueError("Путь к аудиофайлу должен быть непустой строкой.")
    _ensure_mixer()
    _sync_system_volume()
    if _PYGAME_AVAILABLE:
        mixer.music.load(file_path)
        _apply_volume_to_mixer()
        mixer.music.play(loops=loops)
        _is_paused = False

def pause() -> None:
    """Ставит воспроизведение на паузу."""
    global _is_paused
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.pause()
        _is_paused = True

def resume() -> None:
    """Возобновляет воспроизведение после паузы."""
    global _is_paused
    if _PYGAME_AVAILABLE and _is_initialized:
        _sync_system_volume()
        mixer.music.unpause()
        _is_paused = False

def stop() -> None:
    """Останавливает воспроизведение."""
    global _is_paused
    if _PYGAME_AVAILABLE and _is_initialized:
        mixer.music.stop()
        _is_paused = False

def set_volume(level: int) -> None:
    """Устанавливает громкость в диапазоне от 0 до 100."""
    global _volume_level, _volume_source
    if isinstance(level, bool) or not isinstance(level, (int, float)):
        raise TypeError("Уровень громкости должен быть числом.")
    clamped = max(0, min(100, int(level)))
    _volume_level = clamped
    _volume_source = "manual"
    _apply_volume_to_mixer()
    print(f"Громкость: {clamped}", flush=True)

def get_volume_info() -> dict[str, object]:
    """Возвращает текущий уровень громкости (0..100) и источник ('device', 'default' или 'manual')."""
    _ensure_mixer()
    _sync_system_volume()
    return {
        "level": _volume_level,
        "source": _volume_source,
    }