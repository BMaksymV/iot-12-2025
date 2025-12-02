class TimeConverter:
    def __init__(self, hours=0, minutes=0, seconds=0):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def get_hours(self):
        return self.hours

    def get_minutes(self):
        return self.minutes

    def get_seconds(self):
        return self.seconds

    def set_hours(self, hours):
        self.hours = hours

    def set_minutes(self, minutes):
        self.minutes = minutes

    def set_seconds(self, seconds):
        self.seconds = seconds

    def convert_to_seconds(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds

    def from_seconds_in_time(self, total_seconds):
        self.hours = total_seconds // 3600
        self.minutes = (total_seconds % 3600) // 60
        self.seconds = total_seconds % 60

    def output_converted_time(self, value=None):
        if value is None:
            print(f"Час: {self.hours}:{self.minutes}:{self.seconds}")
            print(f"Час в секундах: {self.convert_to_seconds()}")
        else:
            self.from_seconds_in_time(value)
            print(f"{value} секунд = {self.hours}:{self.minutes}:{self.seconds}")
        
    def __del__(self):
        print("Об’єкт TimeConverter видалено")


def main():
    print("Запуск програми")

    time_1 = TimeConverter(1, 30, 15)

    print("\nВиведення часу та його значення в секундах:")
    time_1.output_converted_time()

    print("\nПеретворення секунд в формат часу:")
    time_1.output_converted_time(3671)

if __name__ == "__main__":
    main()