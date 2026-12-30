
import csv
from datetime import date

from rides.models import Cab, Destination
from django.core.management.base import BaseCommand, CommandError
from django.core.exceptions import ValidationError
from django.db import IntegrityError

class Command(BaseCommand):
    help = "Load cabs from a CSV file"

    def add_arguments(self, parser):
        parser.add_argument("path")

    def handle(self, *args, **options):
        path = options["path"]

        added = 0
        existed = 0
        s = 0

        try:
            with open(path, mode="r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                for i, r in enumerate(reader, start=2):
                    try:
                        destination = Destination.objects.get(
                            name__iexact=r["destination"]
                        )
                        vehicle_number = r["vehicle_number"]
                        driver_name = r["driver_name"]
                        driver_phone = r["driver_phone"]
                        timeslot = int(r["timeslot"])
                        cab_date = date.fromisoformat(r["date"])
                        seats = int(r["seats"])
                        total_fare = int(r["total_fare"])

                        if Cab.objects.filter(
                            vehicle_number=vehicle_number,
                            date=cab_date,
                            timeslot=timeslot
                        ).exists():
                            self.stdout.write(
                                f"row {i}: already loaded"
                            )
                            existed += 1
                            continue

                        cab = Cab(
                            vehicle_number=vehicle_number,
                            driver_name=driver_name,
                            driver_phone=driver_phone,
                            destination=destination,
                            timeslot=timeslot,
                            date=cab_date,
                            seats=seats,
                            total_fare=total_fare,
                        )
                        cab.full_clean()
                        cab.save()
                        added += 1

                    except Destination.DoesNotExist:
                        self.stdout.write(
                            f"row {i} skipped: destination not found"
                        )
                        s += 1
                    except (ValidationError, ValueError, KeyError) as e:
                        self.stdout.write(
                            f"row {i} skipped: {e}"
                        )
                        s += 1
                    except IntegrityError as e:
                        self.stdout.write(
                            f"row {i} skipped: database constraint violation - {e}"
                            )
                        s += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"Import complete: {added} added, "
                    f"{existed} already existed, {s} skipped."
                )
            )

        except FileNotFoundError:
            raise CommandError(f"File not found: {path}")
