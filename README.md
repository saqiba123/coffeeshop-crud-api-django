# CoffeeShop CRUD API (Django) and React Frontend Workspace

This repository contains a Django REST API for managing coffee shop orders. In this workspace, the backend is expected to run on port 3001, and a separate React frontend (if present in the workspace) is expected to run on port 3000.

The backend exposes both JSON CRUD endpoints under `/api/` and interactive API documentation via Swagger UI and ReDoc.

## Repository layout

The key directories in this workspace are:

- `coffeeshop-crud-api-django/`: Django project (this README lives here)
  - `coffeeshop/`: Django project settings/URLs
  - `orders/`: Orders app (models, serializers, views, routes)
  - `schema.yaml`: A checked-in OpenAPI schema snapshot
- `react-todo-frontend_workspace/react-todo-frontend/`: React frontend (separate container/workspace directory, if present)

## Prerequisites

For local development you typically need:

- Python 3 (recommended: a recent 3.x)
- pip
- Node.js + npm (only if running the React frontend)

## Backend (Django API) setup

All commands below assume you are in `coffeeshop-crud-api-django/`.

### 1) Create and activate a virtual environment

```bash
cd coffeeshop-crud-api-django
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

Note: `requirements.txt` has been normalized to a standard UTF-8 text format. If you have a stale local copy from before this change and `pip` fails to parse it in your environment, re-pull the repository or re-save the file as UTF-8 and re-run the install.

#### Dependency update notes

- Python/Django dependency pins were refreshed for compatibility with Python 3.12 and Django 5.2.x.
- React frontend dependency updates could not be applied in this workspace because no `package.json` / JS lockfile was found. Follow-up: ensure the React frontend source (including `package.json`) is present in this repo/workspace, then run `npm install` (and commit the resulting lockfile changes).

### 3) Run migrations

```bash
python manage.py migrate
```

### 4) (Optional) Create an admin user

```bash
python manage.py createsuperuser
```

## Running the backend (port 3001)

Start the Django development server bound to port 3001:

```bash
python manage.py runserver 0.0.0.0:3001
```

Once running, you should be able to access:

- Admin UI: `http://localhost:3001/admin/`

## API documentation (OpenAPI / Swagger / ReDoc)

The backend uses `drf-spectacular` to serve an OpenAPI schema and interactive docs.

When the server is running:

- OpenAPI schema (dynamic): `GET http://localhost:3001/api/schema/`
- Swagger UI: `http://localhost:3001/swagger/`
- ReDoc: `http://localhost:3001/redoc/`

A static OpenAPI snapshot is also committed at:

- `coffeeshop-crud-api-django/schema.yaml`

## API endpoints (Orders)

All order routes are mounted under `/api/` (see `coffeeshop/urls.py` and `orders/urls.py`).

### Orders collection

- `GET /api/orders/`  
  Returns a list of orders.

- `POST /api/orders/`  
  Creates a new order.

### Order detail

- `GET /api/orders/<id>/`  
  Retrieves a single order.

- `PUT /api/orders/<id>/`  
  Updates an order.

- `DELETE /api/orders/<id>/`  
  Deletes an order.

### Order data model (high level)

The OpenAPI schema (`/api/schema/` and `schema.yaml`) describes the `Order` shape. In general:

- `customer_name` is required (max length 100)
- `coffee_type` is required (max length 50)
- `size` is required (max length 30)
- `price` is required (decimal-like string)
- `quantity` is a non-negative integer
- `created_at` is read-only
- `user` is read-only

For the authoritative, current contract, prefer the served schema at `/api/schema/` while the backend is running.

## Environment variables and configuration

This project currently uses Django settings from `coffeeshop/settings.py` and defaults to:

- SQLite database at `coffeeshop-crud-api-django/db.sqlite3`
- `DEBUG = True`

No `.env` file is present in this repository snapshot, and the settings file currently contains a hard-coded `SECRET_KEY` suitable only for development. For production usage you should move secrets (like `SECRET_KEY`) into environment variables and set `ALLOWED_HOSTS` appropriately.

## Running the React frontend (port 3000)

If the React frontend exists in your workspace at `react-todo-frontend_workspace/react-todo-frontend/`, it is expected to run on port 3000.

Typical commands (run in the frontend directory):

```bash
cd react-todo-frontend_workspace/react-todo-frontend
npm install
npm start
```

Then open:

- `http://localhost:3000/`

### Backend ↔ frontend connectivity

If the frontend is configured to call the backend, it should target:

- Backend base URL: `http://localhost:3001/`
- Orders API base path: `/api/orders/`

If you encounter browser CORS errors while connecting the frontend to the API, you will need to add/enable CORS handling in the Django backend (this is not currently documented or configured in `coffeeshop/settings.py`).

## Development workflow tips

If you run both services during development:

1. Start the Django API on `http://localhost:3001/`
2. Start the React frontend on `http://localhost:3000/`
3. Use Swagger UI (`/swagger/`) to quickly explore and test backend endpoints.

## Troubleshooting

### Port already in use

If port 3001 (backend) or 3000 (frontend) is already in use, stop the other process using that port or choose another port.

### `pip install -r requirements.txt` fails due to encoding

If `pip` complains about invalid characters while reading `requirements.txt`, open the file in an editor and re-save it as UTF-8, then try again.

## References

- Backend URL routing: `coffeeshop-crud-api-django/coffeeshop/urls.py`
- Orders routing: `coffeeshop-crud-api-django/orders/urls.py`
- OpenAPI schema snapshot: `coffeeshop-crud-api-django/schema.yaml`
- Dependencies: `coffeeshop-crud-api-django/requirements.txt`
