My-Playeer 

A modular Python music player featuring playlist management, playback ordering modes, play statistics tracking, and integration tests.
Key Features

    Playlist Management (src/playlist.py): add, remove, and retrieve tracks with duplicate protection.

    Playback Order (src/order.py): supports sequence, shuffle, and repeat modes, computing next and previous track indices.

    Audio Playback (src/audio_player.py): play audio files, pause, stop, and adjust volume.

    Statistics (src/stats.py): track play counts and build top-played track rankings.

    Playback Logic & Entry Point (src/program_logic.py, src/main.py): coordinates modules and manages current player state.

Project Structure

    src/ — source modules (main.py, program_logic.py, playlist.py, order.py, audio_player.py, stats.py).

    tests/ — unit and integration tests (unittest).

    configs/ — configuration files (such as settings.ini).

    docs/ — project documentation and design artifacts.

    README.md — bilingual project documentation (English and Russian).

    .gitignore — ignored files and directories.

    LICENSE — project license (MIT).

Running Tests

From the repository root with your virtual environment activated, run:

python -m unittest discover -s tests
License

This project is licensed under the MIT License. See LICENSE for details.
Avtor: taneri (Gildt)

My-Playeer(ru text)

Модульный музыкальный плеер на Python с управлением плейлистом, режимами воспроизведения, учётом статистики прослушиваний и интеграционными тестами.
Основные возможности

    Управление плейлистом (src/playlist.py): добавление, удаление и получение треков (с защитой от дубликатов).

    Порядок воспроизведения (src/order.py): поддержка режимов sequence, shuffle и repeat, расчёт следующего и предыдущего трека.

    Воспроизведение звука (src/audio_player.py): запуск аудиофайлов, пауза, остановка и регулировка громкости.

    Статистика (src/stats.py): учёт количества прослушиваний и формирование списка популярных треков.

    Логика управления (src/program_logic.py и src/main.py): связка модулей и управление текущим состоянием плеера.

Структура проекта

    src/ — исходный код модулей (main.py, program_logic.py, playlist.py, order.py, audio_player.py, stats.py).

    tests/ — модульные и интеграционные тесты (unittest).

    configs/ — конфигурационные файлы (например, settings.ini).

    docs/ — документация и проектные материалы.

    README.md — описание проекта на двух языках (английском и русском).

    .gitignore — список игнорируемых файлов и папок.

    LICENSE — лицензия проекта (MIT).

Запуск тестов

Из корня репозитория в активированном виртуальном окружении выполните:

python -m unittest discover -s tests
Лицензия

Проект распространяется под лицензией MIT. Подробности смотрите в файле LICENSE.
Автор: taneri (Гильдт)
