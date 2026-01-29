import csv
import os


class Process:
    def __init__(self, process_id, arrival_time, burst_time, priority):
        self.process_id = process_id
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.priority = priority

        self.start_time = None
        self.completion_time = None
        self.waiting_time = None
        self.turnaround_time = None

    def __repr__(self):
        return f"Process({self.process_id}, AT={self.arrival_time}, BT={self.burst_time}, P={self.priority})"


def read_csv(filename):
    processes = []

    if not os.path.isfile(filename):
        print(f"File Not Found: {filename}")
        return processes

    try:
        with open(filename, encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for line_num, row in enumerate(reader, start=2):
                try:
                    at = int(row["arrival_time"])
                    bt = int(row["burst_time"])
                    pr = int(row["priority"])

                    if at < 0 or bt <= 0 or pr <= 0:
                        print(f"Line {line_num}: Inaccurate Data")
                        continue

                    processes.append(
                        Process(
                            row["process_id"],
                            at,
                            bt,
                            pr
                        )
                    )

                except (ValueError, KeyError):
                    print(f"Line {line_num}: Wrong Format")

        print(f"Read Success: {len(processes)} process")
        return processes

    except Exception as e:
        print("Error When Reading File:", e)
        return processes
def normalize_processes(processes):
    return sorted(processes, key=lambda p: p.arrival_time)