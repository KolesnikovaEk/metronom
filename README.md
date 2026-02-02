# Metronome (PyQt5)

Desktop-приложение “metronome” для музыкантов: метроном с выбором звука, настройкой темпа (BPM), визуальной индикацией и справочными таблицами (SQLite).

## Возможности
- Настройка темпа (BPM)
- Выбор звука (8 вариантов)
- Визуальная индикация удара (мигание/цвет)
- Режим “дирижирования” под музыкальные размеры
- Справочник темпов и размеров: просмотр/редактирование через SQLite

## Технологии
- Python 3
- PyQt5 (GUI, Qt Designer `.ui`)
- QtMultimedia (звук)
- SQLite (встроенная база)
- Pillow (работа с изображениями)

## Требования
- Linux / Windows / macOS
- Python 3.10+


## Установка и запуск (Ubuntu)
```bash
# 1) Установить системные пакеты
sudo apt update
sudo apt install -y python3-venv python3-pip

# 2) Перейти в папку проекта (пример)
cd ~/Desktop/projects/metronom

# 3) Создать виртуальное окружение и активировать его
python3 -m venv .venv
source .venv/bin/activate

# 4) Установить зависимости
pip install -r requirements.txt

# 5) Запустить приложение
python src/metronome.py
