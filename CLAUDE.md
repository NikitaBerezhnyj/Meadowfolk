# Meadowfolk

Cozy village-builder на Godot. Дизайн — `docs/GDD.md`, план — `docs/ROADMAP.md`, арт — `docs/ART.md`.

## Мова

- Документи й спілкування — українською. Код, імена файлів, коміти — англійською.
- Жодного тексту для гравця в коді чи сценах: лише ключі перекладу (`tr("UI_BUILD")`), рядки — у `locale/strings.csv`.

## Стек

- Godot 4.7.2, GDScript зі статичною типізацією (`var x: int`, `-> void`).
- Плагін Godot AI (MCP) для роботи з відкритим редактором.
- Blender (headless) для моделей: `blender -b -P art/blender/<name>.py`. На цій машині Blender із Microsoft Store, тому запуск такий: `blender-launcher -b -P art/blender/<name>.py` (stdout не видно).
- Новий колір палітри: дописати в `art/palette.py` і в таблицю `docs/ART.md`, потім `python art/palette.py`.
- Матеріал моделі в Blender називається `palette`; в імпорті `.glb` він підміняється на `assets/materials/toon.tres` (див. `assets/models/test_cube.glb.import`).

## Структура

```
docs/              дизайн, план, арт
art/palette.py     кольори палітри → assets/textures/palette.png і UV-клітинки для моделей
art/blender/       скрипти моделей (джерело правди для .glb)
assets/            models/ textures/ materials/ icons/ audio/
addons/godot_ai/   плагін Godot AI (MCP); не потрапляє в білд
locale/            strings.csv
game/              код і сцени за доменами: world/ time/ village/ ui/ save/
```

## Архітектура

- Симуляція — звичайні дані (класи на `RefCounted`), оновлюються фіксованим тіком і не знають про ноди. Візуал (ноди, сцени) лише читає стан і показує його.
- Визначення будівель, квітів тощо — ресурси `.tres`, а не константи в коді.
- Сейв — JSON із полем `version`; формат змінюється лише разом із міграцією.
- Світ генерується з сіду детерміновано: той самий сід дає ту саму мапу.
