from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, event: str, temperature: int) -> None:
        pass


class WeatherStation:
    def __init__(self) -> None:
        self._observers: list[Observer] = []
        self._temperature = 20

    def subscribe(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unsubscribe(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def set_temperature(self, temperature: int) -> None:
        self._temperature = temperature
        self._notify("Температура изменилась")

    def _notify(self, event: str) -> None:
        for observer in self._observers:
            observer.update(event, self._temperature)


class PhoneDisplay(Observer):
    def update(self, event: str, temperature: int) -> None:
        print(f"Телефон получил событие: {event}. Сейчас {temperature} C")


class WindowDisplay(Observer):
    def update(self, event: str, temperature: int) -> None:
        print(f"Экран на окне получил событие: {event}. Сейчас {temperature} C")


class HeatingSystem(Observer):
    def update(self, event: str, temperature: int) -> None:
        if temperature < 18:
            print("Обогреватель: включаю нагрев")
        else:
            print("Обогреватель: нагрев не нужен")


if __name__ == "__main__":
    station = WeatherStation()

    phone = PhoneDisplay()
    window = WindowDisplay()
    heater = HeatingSystem()

    station.subscribe(phone)
    station.subscribe(window)
    station.subscribe(heater)

    station.set_temperature(16)
    station.unsubscribe(window)
    station.set_temperature(23)
