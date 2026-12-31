import csv
from datetime import UTC, datetime
from pathlib import Path


class DailyActivityBot:
    def __init__(self):
        # Find the project root (one level above scripts/)
        self.project_dir = Path(__file__).resolve().parents[1]
        self.data_dir = self.project_dir / "data"
        self.csv_file = self.data_dir / "daily_activity.csv"

        self.data_dir.mkdir(parents=True, exist_ok=True)

    def get_today(self):
        return datetime.now(UTC).date().isoformat()

    def create_csv(self):
        if not self.csv_file.exists():
            with open(self.csv_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["date", "activity", "status"])

    def update_activity(self):
        today = self.get_today()
        self.create_csv()

        with open(self.csv_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            dates = [row["date"] for row in reader]

        if today not in dates:
            with open(self.csv_file, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(
                    [today, "Python learning and coding practice", "completed"]
                )

            print(f"Activity recorded for {today}")
        else:
            print("Today's activity already exists")


if __name__ == "__main__":
    bot = DailyActivityBot()
    bot.update_activity()
