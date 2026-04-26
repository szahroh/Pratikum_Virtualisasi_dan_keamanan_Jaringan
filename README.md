# Tugas Dockerize Aplikasi Web Sederhana

Project ini adalah aplikasi web berbasis Flask yang terhubung dengan Redis untuk menghitung jumlah kunjungan, dengan Nginx sebagai reverse proxy.

## Fitur & Kriteria
- **Web App**: Python Flask (Base: Alpine, User: Non-root).
- **Database**: Redis (Official Alpine image).
- **Reverse Proxy**: Nginx (Alpine).
- **Orchestration**: Docker Compose.

## Cara Menjalankan
Cukup jalankan satu perintah berikut di folder root:
```bash
docker compose up -d
