# Changelog

## v0.1.0 - Rilis awal PID dengan anti-windup

### Fitur
- Struktur monorepo robot (`hardware`, `firmware`, `ros2_ws/src`, `docker`, `docs`, `.github/workflows`) sesuai Contoh 5.2.
- Konfigurasi `.gitignore` dan `.gitattributes` (Git LFS untuk `*.stl`, `*.dae`, `*.step`) sesuai Contoh 5.1.
- Kontroler PID sederhana (`firmware/pid.py`) dengan gain default `Kp=1.2`, `Ki=0.4`, `Kd=0.05`.
- Fitur anti-windup (clamping integrator) dengan batas keluaran `output_limits` (PR #2, direview dan disetujui oleh `@Akmal-0`, menutup Issue #1).
- Pipeline CI GitHub Actions (`robot-ci`) yang menjalankan unit test `pytest` pada setiap Pull Request dan push ke `main` serta tag `v*`.

### Catatan
- Rilis ini disusun untuk Tugas Praktikum Pendahuluan Modul Version Control & CI/CD untuk Robotika (Week 8).
