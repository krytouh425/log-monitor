# Модуль уведомлений — оповещаем команду о проблемах в логах
# Используется дежурным администратором для быстрого реагирования

from datetime import datetime


class NotifierAdmin:
    def __init__(self, zapisi):
        self.zapisi = zapisi
        self.vremya = datetime.now()

    def _oshibki(self):
        return [z for z in self.zapisi if z.uroven == "ERROR"]

    def _preduprezhdeniya(self):
        return [z for z in self.zapisi if z.uroven == "WARN"]

    def _kriticheskie(self, porog=10):
        # критично если ошибок больше порога
        return len(self._oshibki()) >= porog

    def sformirovat(self):
        oshibki = self._oshibki()
        preduprezhdeniya = self._preduprezhdeniya()
        kriticheskie = self._kriticheskie()

        print(f"\n{'=' * 50}")
        print(f"  УВЕДОМЛЕНИЕ АДМИНИСТРАТОРУ")
        print(f"  Время: {self.vremya.strftime('%d.%m.%Y %H:%M')}")
        print(f"{'=' * 50}")

        if kriticheskie:
            print(f"\n  🚨 КРИТИЧЕСКАЯ СИТУАЦИЯ!")
            print(f"  Обнаружено {len(oshibki)} ошибок — требуется вмешательство!")

        if oshibki:
            print(f"\n  Последние ошибки ({len(oshibki)}):")
            for z in oshibki[-5:]:
                ist = f"[{z.istochnik}] " if z.istochnik else ""
                print(f"    {z.vremya.strftime('%H:%M:%S')} {ist}{z.soobshenie}")

        if preduprezhdeniya:
            print(f"\n  Предупреждения: {len(preduprezhdeniya)}")

        if not oshibki and not preduprezhdeniya:
            print(f"\n  ✓ Система работает штатно")

        print(f"{'=' * 50}\n")