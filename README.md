# ecommerce-backend-fastapi

E-Commerce & Order Management API (FastAPI, PostgreSQL).

## Yêu cầu

- Python 3.10+
- Docker Desktop

## Chạy dự án

1. Tạo file `.env` từ file mẫu:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Khởi động PostgreSQL bằng Docker Compose:

   ```powershell
   docker compose up -d
   ```

3. Cài thư viện:

   ```powershell
   pip install -r requirements.txt
   ```

4. Chạy server:

   ```powershell
   uvicorn main:app --reload
   ```

5. Mở tài liệu API (Swagger UI): http://127.0.0.1:8000/docs

## Kiểm tra

- `GET /healthz` trả về trạng thái service và timestamp hiện tại.
