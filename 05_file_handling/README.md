# Module 05 - File Handling

## Overview

This module demonstrates how Python reads and writes files using a practical automotive example.

Instead of using generic text files, we process vehicle telemetry logs and generate health reports similar to what is done in fleet monitoring and automotive diagnostics.

---

## Concepts Covered

- `open()`
- `with`
- `read()`
- `for line in file`
- `split()`
- `strip()`
- `startswith()`
- `write()`

---

## Files

| File | Description |
|------|-------------|
| `vehicle_logs.txt` | Sample vehicle telemetry data |
| `file_handling.py` | Reads telemetry data and generates a Vehicle Health Report |
| `unhealthy_report.py` | Displays only unhealthy vehicles with their issues |
| `write_file.py` | Demonstrates writing reports to a text file |
| `line_by_line_reader.py` | Demonstrates reading files line-by-line using `for line in file` |

---

## Automotive Example

The programs analyse vehicle health based on:

- Battery Level
- Temperature

Vehicles with:

- Battery below **20%**
- Temperature above **95°C**

are reported as unhealthy.

---

## Sample Output

```text
Vehicle Health Report
---------------------
BMW iX - High Temperature
Volvo XC90 - Needs Charging
BMW i4 - Needs Charging
BMW i4 - High Temperature
```

---

## Learning Outcome

After completing this module, you will be able to:

- Read text files
- Process structured data
- Generate reports
- Write output files
- Read files line-by-line
- Apply file handling concepts to real-world automotive datasets