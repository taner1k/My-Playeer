import sys
from pathlib import Path

_SRC_DIR = str(Path(__file__).resolve().parent)
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

import audio_player
import playlist
import program_logic
import stats

ALLOWED_MODES = ("sequence", "shuffle", "repeat")
ALLOWED_EXTENSIONS = {".mp3", ".wav", ".ogg", ".flac", ".m4a"}


def print_menu() -> None:
    print("\n=== МУЗЫКАЛЬНЫЙ ПЛЕЕР ===")
    print("1. Добавить трек по пути")
    print("2. Воспроизвести текущий трек")
    print("3. Следующий трек")
    print("4. Предыдущий трек")
    print("5. Сменить режим (sequence / shuffle / repeat)")
    print("6. Пауза / Возобновление / Стоп / Громкость")
    print("7. Показать топ треков по статистике")
    print("0. Выход")


def handle_add_track() -> None:
    while True:
        raw_path = input("Введите путь к аудиофайлу (или Enter для отмены): ").strip().strip('"')
        if not raw_path:
            print("Добавление трека отменено.")
            return

        file_path = Path(raw_path)
        try:
            if not file_path.is_file():
                raise FileNotFoundError(f"Файл не найден: {raw_path}")
            if file_path.suffix.lower() not in ALLOWED_EXTENSIONS:
                allowed_list = ", ".join(sorted(ALLOWED_EXTENSIONS))
                raise ValueError(f"Неподдерживаемый формат '{file_path.suffix}'. Доступны: {allowed_list}")
            if not playlist.add_track(str(file_path)):
                print("Этот трек уже есть в плейлисте.")
                return
            print(f"Трек '{file_path.name}' добавлен.")
            return
        except (FileNotFoundError, ValueError, OSError) as err:
            print(f"Ошибка ввода ({err}). Введите корректный путь ещё раз.")


def handle_change_mode() -> None:
    while True:
        mode = input("Введите режим (sequence, shuffle, repeat) или Enter для отмены: ").strip().lower()
        if not mode:
            print("Смена режима отменена.")
            return

        try:
            if mode not in ALLOWED_MODES:
                raise ValueError(f"Неизвестный режим '{mode}'")
            program_logic.set_playback_mode(mode)
            print(f"Установлен режим: {mode}")
            return
        except (ValueError, TypeError):
            print(f"Неверный режим '{mode}'. Доступны только: {', '.join(ALLOWED_MODES)}. Попробуйте снова.")


def handle_audio_controls() -> None:
    while True:
        action = input("Действие (pause / resume / stop / vol) или Enter для отмены: ").strip().lower()
        if not action:
            print("Действие отменено.")
            return

        if action == "pause":
            try:
                audio_player.pause()
                print("Воспроизведение поставлено на паузу.")
            except Exception as err:
                print(f"Не удалось поставить на паузу: {err}")
            return

        if action == "resume":
            try:
                audio_player.resume()
                print("Воспроизведение возобновлено.")
            except Exception as err:
                print(f"Не удалось возобновить воспроизведение: {err}")
            return

        if action == "stop":
            try:
                program_logic.stop_playback()
                print("Воспроизведение остановлено.")
            except Exception as err:
                print(f"Не удалось остановить воспроизведение: {err}")
            return

        if action == "vol":
            while True:
                raw_level = input("Введите громкость (0-100) или Enter для отмены: ").strip()
                if not raw_level:
                    print("Изменение громкости отменено.")
                    return
                try:
                    level = int(raw_level)
                    if not (0 <= level <= 100):
                        raise ValueError("Громкость должна быть в диапазоне от 0 до 100")
                    audio_player.set_volume(level)
                    return
                except ValueError:
                    print("Ошибка: введите целое число от 0 до 100.")

        if action in ("info", "vol_info"):
            info = audio_player.get_volume_info()
            source_labels = {
                "device": "устройство",
                "manual": "ручная установка",
                "default": "значение по умолчанию",
            }
            source_label = source_labels.get(str(info["source"]), "значение по умолчанию")
            print(f"Текущая громкость: {info['level']}% (источник: {source_label})")
            return

        print("Неизвестное действие. Выберите pause, resume, stop или vol.")


def main() -> None:
    while True:
        program_logic.sync_playback()
        print_menu()
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            handle_add_track()

        elif choice == "2":
            if not playlist._tracks:
                print("Плейлист пуст. Сначала добавьте трек.")
                continue
            try:
                program_logic.play_current()
                print("Воспроизведение запущено.")
            except Exception as err:
                print(f"Ошибка при запуске трека: {err}")

        elif choice == "3":
            if not playlist._tracks:
                print("Плейлист пуст. Невозможно переключить трек.")
                continue
            try:
                program_logic.next_track()
                print("Переключено на следующий трек.")
            except Exception as err:
                print(f"Ошибка при переключении на следующий трек: {err}")

        elif choice == "4":
            if not playlist._tracks:
                print("Плейлист пуст. Невозможно переключить трек.")
                continue
            try:
                program_logic.prev_track()
                print("Переключено на предыдущий трек.")
            except Exception as err:
                print(f"Ошибка при переключении на предыдущий трек: {err}")

        elif choice == "5":
            handle_change_mode()

        elif choice == "6":
            handle_audio_controls()

        elif choice == "7":
            top = stats.get_top_tracks()
            if not top:
                print("Статистика прослушиваний пока пуста.")
            else:
                for idx, item in enumerate(top, start=1):
                    print(f"{idx}. {item['track_id']} — прослушиваний: {item['plays']}")

        elif choice == "0":
            try:
                program_logic.stop_playback()
            except Exception:
                pass
            print("Выход из плеера.")
            break

        else:
            print("Неверный пункт меню, выберите число из списка.")


if __name__ == "__main__":
    main()