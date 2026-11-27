
import argparse

from os_sim.cpu import fcfs, sjf, priority_scheduling, round_robin
from os_sim.memory import first_fit, best_fit, worst_fit
from os_sim.disk import fcfs_disk, sstf, scan, c_scan
from os_sim.deadlock import bankers_safety, detect_deadlock


def show(title, result):
    print(f"\n--- {title} ---")
    for key, value in result.items():
        print(f"{key}: {value}")


def demo():
    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3},
    ]

    show("CPU - FCFS", fcfs(processes))
    show("CPU - SJF", sjf(processes))
    show("CPU - Priority", priority_scheduling(processes))
    show("CPU - Round Robin", round_robin(processes, 2))

    blocks = [100, 500, 200, 300, 600]
    alloc = [212, 417, 112, 426]

    show("Memory - First Fit", first_fit(blocks, alloc))
    show("Memory - Best Fit", best_fit(blocks, alloc))
    show("Memory - Worst Fit", worst_fit(blocks, alloc))

    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53
    disk_size = 200

    show("Disk - FCFS", fcfs_disk(requests, head))
    show("Disk - SSTF", sstf(requests, head))
    show("Disk - SCAN", scan(requests, head, disk_size))
    show("Disk - C-SCAN", c_scan(requests, head, disk_size))

    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    maximum = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]

    available = [3, 3, 2]

    show("Banker's Safety", bankers_safety(allocation, maximum, available))

    show(
        "Deadlock Detection",
        detect_deadlock(allocation, [[0, 0, 0]] * 5, available)
    )


def demo_cpu():
    p = [
        {"pid": "P1", "arrival": 0, "burst": 5, "priority": 2},
        {"pid": "P2", "arrival": 1, "burst": 3, "priority": 1},
        {"pid": "P3", "arrival": 2, "burst": 8, "priority": 3}
    ]

    show("FCFS", fcfs(p))
    show("SJF", sjf(p))
    show("Priority", priority_scheduling(p))
    show("Round Robin", round_robin(p, 2))


def demo_memory():
    blocks = [100, 500, 200, 300, 600]
    processes = [212, 417, 112, 426]

    print("\nMemory Blocks:", blocks)
    print("Processes:", processes)

    show("First Fit", first_fit(blocks, processes))
    show("Best Fit", best_fit(blocks, processes))
    show("Worst Fit", worst_fit(blocks, processes))


def demo_disk():
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53
    disk_size = 200

    show("FCFS", fcfs_disk(requests, head))
    show("SSTF", sstf(requests, head))
    show("SCAN", scan(requests, head, disk_size))
    show("C-SCAN", c_scan(requests, head, disk_size))



def menu():
    while True:
        print("\n===================================")
        print("       OS RESOURCE MANAGER")
        print("             By Nakul")
        print("===================================")

        print("1. Run all sample demonstrations")
        print("2. CPU scheduling")
        print("3. Memory allocation")
        print("4. Disk scheduling")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("Running all demonstrations...")
            demo()

        elif choice == "2":
            print("Opening CPU scheduling...")
            demo_cpu()

        elif choice == "3":
            print("Opening Memory allocation...")
            demo_memory()

        elif choice == "4":
            print("Opening Disk scheduling...")
            demo_disk()

        elif choice == "5":
            print("Exiting. Thank you, Nakul!")
            break

        else:
            print("Invalid option. Enter 1-5.")



if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="OS Resource Manager - prepared by Nakul"
    )

    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run all sample demonstrations"
    )

    args = parser.parse_args()

    if args.demo:
        demo()
    else:
        menu()
