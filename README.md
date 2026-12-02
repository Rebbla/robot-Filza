# robot-Filza

Repositori monorepo untuk tugas praktikum Version Control & CI/CD untuk Robotika (Week 8).

| | |
|---|---|
| **Nama** | Filza Khairi Rahmansyah |
| **NIM** | 4222401062 |
| **GitHub** | [@Rebbla](https://github.com/Rebbla) |

## Struktur Monorepo

```text
robot-Filza/
├── hardware/            # skematik KiCad, BOM, tautan CAD
├── firmware/            # low level: kontroler PID (Python)
├── ros2_ws/src/         # robot_description, robot_control, robot_navigation, robot_perception
├── docker/              # lingkungan build yang reproducible
├── docs/                # arsitektur, ADR, panduan
└── .github/workflows/   # definisi pipeline CI/CD
```

## Menjalankan Unit Test

```bash
pip install pytest
pytest -v
```
