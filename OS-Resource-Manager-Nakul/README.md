# OS Resource Manager
**Prepared by: Nakul**

A Python-based Operating Systems capstone that demonstrates CPU scheduling, memory allocation,
disk scheduling, and deadlock avoidance/detection. It runs on Ubuntu, Windows, and macOS using
Python 3.9+ and has no third-party dependencies.

## Run
```bash
python3 main.py
```
On Windows:
```powershell
py main.py
```

Run the sample demonstrations:
```bash
python3 main.py --demo
```

Run automated tests:
```bash
python3 -m unittest discover -s tests -v
```

## Modules
- `os_sim/cpu.py`: FCFS, non-preemptive SJF, non-preemptive Priority, Round Robin.
- `os_sim/memory.py`: First Fit, Best Fit, Worst Fit.
- `os_sim/disk.py`: FCFS, SSTF, SCAN, C-SCAN.
- `os_sim/deadlock.py`: Banker's safety algorithm and deadlock detection.
- `main.py`: interactive menu and demonstration mode.

## Project identity
Student name: **Nakul**  
University: **KR Mangalam University**  
University roll number: **2401010025**  
Project: **OS Resource Manager**  
Subject: Operating Systems

Fill in your college name, university roll number, course/section, and guide name yourself before submitting. Do not submit sample output as if it were collected from your own machine; run the project and capture your own screenshots.
