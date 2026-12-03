# SE 490 – Group 2: DJI Drone Aerial Avatar System

## Project Overview

This repository contains the USB diagnostic development completed by Group 2 during the Fall 2026 semester for SE 490 at St. Cloud State University.

The primary focus is Ticket #72: Standalone PC-to-Drone USB Bypass & Direct Telemetry Interface for the DJI Mini 2.

## Developed Files

| File | Description |
| --- | --- |
| comm_serialtalk_test.py | Modified diagnostic utility for investigating USB configurations, interfaces, and endpoints. |
| test_comm_serialtalk_diagnostic.py | Automated tests for USB interface selection and diagnostic behavior. |

The original comm_serialtalk.py is retained as an upstream reference.

## Environment Setup

The project uses Python and a virtual environment.

Required communication packages include:

- PyUSB
- PySerial

Refer to the original repository README for additional installation requirements.

## Automated Testing

From the repository root, with the virtual environment activated, run:

```bash
python -m unittest test_comm_serialtalk_diagnostic.py -v
```

### Test Results

All three automated tests passed during final software verification on December 2, 2026.

The tests verify:

- Rejection of unsupported mass-storage interfaces.
- Selection of a simulated compatible DJI Bulk interface.
- Safe handling when no compatible interface is available.

These automated tests do not require a physical drone.

## Current Development Status

Physical USB testing identified the DJI Mini 2 as a USB mass-storage device. Bulk IN and OUT endpoints were identified; however, an attempted read operation encountered a platform-related USB error.

The diagnostic utility was developed to support further investigation of available USB interfaces.

Direct telemetry communication has not yet been established. Successful live telemetry capture and decoding remain outstanding.

## Future Development – SE 491

- Complete physical USB diagnostic testing.
- Investigate compatible communication interfaces.
- Establish direct telemetry communication.
- Capture and validate actual DUML frames.
- Integrate verified telemetry communication with the main application.

## Related Repository

The remaining Group 2 software development, including GUI modifications, telemetry framing, and USB testing utilities, is maintained in the Tellekynezix repository.

https://github.com/bjjohnson6/Tellekynezix/tree/brittney/sprint3-ticket72

## Upstream Repository

https://github.com/o-gs/dji-firmware-tools

The original upstream licensing and copyright notices are retained.

## Project Team

- Brittney Johnson
- Kayden Denne-Brown
- Logan Blesi
- Simfany Steele

**Course:** SE 490 – Fall 2026

**Instructor:** Professor Omar Al-Azzam