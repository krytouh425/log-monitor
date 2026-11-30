# Модуль планировщика — запускаем задачи мониторинга по расписанию
# Используется для автоматической проверки логов без участия администратора

import time
from datetime import datetime


class PlanirovshhikMonitoringa:
    def __init__(self, filepath, interval_minut=15):
        self.filepath = filepath
        self.interval = interval_minut * 60
        self.zadachi = []
        self.istoriya = []

    def dobavit_zadachu(self, nazvanie, funktsiya):
        # добавляем задачу в расписание
        self.zadachi.append({
            "nazvanie": nazvanie,
            "funktsiya": funktsiya,
            "posledniy_zapusk": None,
            "kolichestvo_zapuskov": 0
        })
        print(f"✓ Задача добавлена: {nazvanie}")

    def _vypolnit_zadachi(self):
        for zadacha in self.zadachi:
            try:
                zadacha["funktsiya"]()
                zadacha["posledniy_zapusk"] = datetime.now().strftime("%H:%M:%S")
                zadacha["kolichestvo_zapuskov"] += 1
                self.istoriya.append({
                    "vremya": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "zadacha": zadacha["nazvanie"],
                    "uspeshno": True
                })
            except Exception as e:
                print(f"! Ошибка в задаче '{zadacha['nazvanie']}': {e}")
                self.istoriya.append({
                    "vremya": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "zadacha": zadacha["nazvanie"],
                    "uspeshno": False
                })

    def pokazat_status(self):
        uspeshno = len([z for z in self.istoriya if z["uspeshno"]])
        neuspeshno = len(self.istoriya) - uspeshno

        print(f"\n{'=' * 45}")
        print(f"  СТАТУС ПЛАНИРОВЩИКА")
        print(f"  Интервал: {self.interval // 60} мин.")
        print(f"  Задач: {len(self.zadachi)}")
        print(f"  Запусков: {len(self.istoriya)} | "
              f"Успешно: {uspeshno} | Ошибок: {neuspeshno}")
        print(f"{'=' * 45}")
        for z in self.zadachi:
            posledniy = z["posledniy_zapusk"] or "не запускалась"
            print(f"  {z['nazvanie']}")
            print(f"    Последний запуск: {posledniy}")
            print(f"    Запусков всего:   {z['kolichestvo_zapuskov']}")
        print(f"{'=' * 45}\n")

    def zapustit(self, max_iteratsiy=None):
        print(f"Планировщик запущен. Интервал: {self.interval // 60} мин.")
        print("Для остановки нажмите Ctrl+C\n")
        iteratsiy = 0

        try:
            while True:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] Выполняю задачи...")
                self._vypolnit_zadachi()
                iteratsiy += 1

                if max_iteratsiy and iteratsiy >= max_iteratsiy:
                    break

                time.sleep(self.interval)

        except KeyboardInterrupt:
            print("\nПланировщик остановлен")
            self.pokazat_status()