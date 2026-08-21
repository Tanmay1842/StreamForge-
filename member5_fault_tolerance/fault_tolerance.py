import time
from prometheus_client import start_http_server, Counter, Gauge

# ============================================================
# STREAM FORGE - MEMBER 5
# FAULT TOLERANCE SIMULATION
# ============================================================

# -------------------- PROMETHEUS METRICS --------------------

PROCESSED_EVENTS = Counter(
    "streamforge_processed_events_total",
    "Total number of processed events"
)

FAILED_WORKERS = Counter(
    "streamforge_failed_workers_total",
    "Total number of worker failures"
)

RECOVERED_WORKERS = Counter(
    "streamforge_recovered_workers_total",
    "Total number of recovered workers"
)

REBALANCES = Counter(
    "streamforge_rebalances_total",
    "Total number of partition rebalances"
)

ACTIVE_WORKERS = Gauge(
    "streamforge_active_workers",
    "Number of active workers"
)

# -------------------- SIMULATED DATA --------------------

PARTITION_EVENTS = {
    0: 0,
    1: 0,
    2: 0,
    3: 0,
    4: 0,
    5: 0,
}

# Six partitions and three workers
partitions = {
    0: "Worker-1",
    1: "Worker-1",
    2: "Worker-2",
    3: "Worker-2",
    4: "Worker-3",
    5: "Worker-3",
}

worker_status = {
    "Worker-1": True,
    "Worker-2": True,
    "Worker-3": True,
}


def update_active_worker_metric():
    ACTIVE_WORKERS.set(
        sum(1 for active in worker_status.values() if active)
    )


def display_state(title="CURRENT SYSTEM STATE"):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    for partition in sorted(partitions):
        worker = partitions[partition]
        status = "ACTIVE" if worker_status[worker] else "FAILED"

        print(
            f"Partition {partition} -> {worker:<10} | "
            f"{status:<6} | "
            f"Checkpoint/Event = {PARTITION_EVENTS[partition]}"
        )

    print("=" * 60)


def process_events():
    """Process one event on every active partition."""

    print("\nProcessing events...")

    for partition in sorted(partitions):

        worker = partitions[partition]

        if worker_status[worker]:

            PARTITION_EVENTS[partition] += 1

            PROCESSED_EVENTS.inc()

            print(
                f"{worker} processed event "
                f"{PARTITION_EVENTS[partition]} "
                f"from partition {partition}"
            )

        else:

            print(
                f"Partition {partition} waiting because "
                f"{worker} is failed."
            )

    update_active_worker_metric()


def fail_worker(worker):
    """Simulate a worker failure."""

    if worker not in worker_status:
        print(f"Unknown worker: {worker}")
        return

    if not worker_status[worker]:
        print(f"{worker} is already failed.")
        return

    worker_status[worker] = False

    FAILED_WORKERS.inc()

    update_active_worker_metric()

    print("\n" + "!" * 60)
    print(f"CHAOS TEST: {worker} HAS FAILED!")
    print("!" * 60)


def rebalance_partitions():
    """Move partitions from failed workers to active workers."""

    active_workers = [
        worker
        for worker, active in worker_status.items()
        if active
    ]

    if not active_workers:

        print("No active workers available.")

        return

    moved = 0

    print("\nStarting partition rebalancing...")

    for partition in sorted(partitions):

        current_worker = partitions[partition]

        if not worker_status[current_worker]:

            counts = {
                worker: list(partitions.values()).count(worker)
                for worker in active_workers
            }

            new_worker = min(
                counts,
                key=counts.get
            )

            partitions[partition] = new_worker

            moved += 1

            print(
                f"Partition {partition}: "
                f"{current_worker} -> {new_worker}"
            )

    if moved:

        REBALANCES.inc()

        print(
            f"Rebalancing completed. "
            f"{moved} partition(s) moved."
        )

    else:

        print("No rebalancing was necessary.")

    update_active_worker_metric()


def recover_worker(worker):
    """Recover a failed worker."""

    if worker not in worker_status:

        print(f"Unknown worker: {worker}")

        return

    if worker_status[worker]:

        print(f"{worker} is already active.")

        return

    print(f"\nRecovering {worker}...")

    time.sleep(2)

    worker_status[worker] = True

    RECOVERED_WORKERS.inc()

    update_active_worker_metric()

    print(
        f"{worker} recovered successfully."
    )

    print(
        "Checkpoint information is preserved."
    )


def print_metrics_help():

    print("\nPrometheus metrics are available at:")

    print(
        "http://localhost:8000/metrics"
    )

    print("\nImportant metrics:")

    print(
        "streamforge_processed_events_total"
    )

    print(
        "streamforge_failed_workers_total"
    )

    print(
        "streamforge_recovered_workers_total"
    )

    print(
        "streamforge_rebalances_total"
    )

    print(
        "streamforge_active_workers"
    )


def main():

    print("\n" + "=" * 60)

    print(
        "       STREAM FORGE - MEMBER 5"
    )

    print(
        "          FAULT TOLERANCE MODULE"
    )

    print("=" * 60)

    # Start Prometheus server
    start_http_server(8000)

    print_metrics_help()

    update_active_worker_metric()

    display_state(
        "INITIAL SYSTEM STATE"
    )

    # Normal processing
    print(
        "\nNormal processing begins..."
    )

    for _ in range(3):

        process_events()

        time.sleep(2)

    # Worker failure
    failed_worker = "Worker-2"

    fail_worker(
        failed_worker
    )

    display_state(
        "AFTER WORKER FAILURE"
    )

    # Rebalance partitions
    rebalance_partitions()

    display_state(
        "AFTER PARTITION REBALANCING"
    )

    # Continue processing
    print(
        "\nProcessing continues after rebalancing..."
    )

    for _ in range(3):

        process_events()

        time.sleep(2)

    # Recover worker
    recover_worker(
        failed_worker
    )

    display_state(
        "AFTER WORKER RECOVERY"
    )

    # Continue processing
    print(
        "\nSystem continues processing..."
    )

    for _ in range(3):

        process_events()

        time.sleep(2)

    print("\n" + "=" * 60)

    print(
        "INITIAL DEMONSTRATION COMPLETED"
    )

    print("=" * 60)

    print(
        "The program will keep running."
    )

    print(
        "Open http://localhost:8000/metrics"
    )

    print(
        "Press Ctrl+C to stop."
    )

    # Keep program running
    while True:

        process_events()

        time.sleep(5)


if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print(
            "\n\nProgram stopped by user."
        )

        print(
            "Member 5 fault-tolerance demo finished."
        )