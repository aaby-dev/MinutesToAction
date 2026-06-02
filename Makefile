.PHONY: dev prod install migrate

install:
	cd backend && pip install -r requirements.txt
	cd frontend && npm install

migrate:
	cd backend && alembic upgrade head

dev:
	@echo "Starting backend on :8000 and frontend on :5173"
	start /B cmd /c "cd backend && uvicorn app.main:app --reload --port 8000"
	cd frontend && npm run dev

prod:
	@echo "Building frontend..."
	cd frontend && npm run build
	@echo "Starting production server on :8000"
	cd backend && uvicorn app.main:app --host 0.0.0.0 --port 8000

test:
	cd backend && python -m pytest tests/ -v
