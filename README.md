# robot-Filza

Repositori monorepo untuk **Tugas Praktikum Pendahuluan — Version Control & CI/CD untuk Robotika (Week 8)**.

Proyek ini mengimplementasikan kontroler PID diskret (`firmware/pid.py`) lengkap dengan fitur **anti-windup (clamping integrator)**, pengujian otomatis menggunakan `pytest` yang dijalankan melalui **GitHub Actions CI (`robot-ci`)**, serta konfigurasi `.gitignore` dan `.gitattributes` (Git LFS untuk berkas 3D/CAD seperti `*.stl`, `*.dae`, dan `*.step`).

| | |
|---|---|
| **Nama** | Filza Khairi Rahmansyah |
| **NIM** | 4222401062 |
| **GitHub** | [@Rebbla](https://github.com/Rebbla) |

## Struktur Monorepo

```text
robot-Filza/
├── hardware/            # skematik KiCad, BOM, tautan CAD
├── firmware/            # low level: kontroler PID & unit test (Python/pytest)
├── ros2_ws/src/         # robot_description, robot_control, robot_navigation, robot_perception
├── docker/              # lingkungan build yang reproducible
├── docs/                # arsitektur, ADR, panduan
├── .github/workflows/   # pipeline CI/CD (robot-ci.yml)
├── .gitignore           # pengecualian berkas build, log, rosbag, env
├── .gitattributes       # pelacakan berkas biner 3D/CAD via Git LFS
└── CHANGELOG.md         # catatan rilis versi
```

## Menjalankan Unit Test

```bash
pip install pytest
pytest -v
```

Workflow CI (`robot-ci`) secara otomatis menjalankan seluruh unit test pada setiap Pull Request ke `main`, push ke `main`, dan rilis tag `v*`.

## Rilis & Changelog

- **v0.1.0** — Rilis awal kontroler PID dengan fitur anti-windup clamping (`output_limits`), unit test (`8 passed`), dan pipeline CI GitHub Actions.

Catatan perubahan lengkap tersedia di [CHANGELOG.md](CHANGELOG.md) dan halaman [Releases](https://github.com/Rebbla/robot-Filza/releases).
