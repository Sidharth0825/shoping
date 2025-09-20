# Shoping API

A Python FastAPI project for a shopping platform.

---

## Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)

---

## Overview

This API lets you manage users, inventory, shop listings, and orders.

---

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sidharth0825/shoping.git
   cd shoping/club_task_3
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   uvicorn main:app --reload
   ```

---

## Usage

The API will be available at `http://localhost:8000/` by default.

---

## API Endpoints

### Authentication

- `POST /auth/user/signup`  
  Register a new user (role: "user" or "admin").
- `POST /auth/login`  
  Login as user (returns access token).
- `POST /auth/admin/login`  
  Login as admin (returns access token).

### Inventory (Admin Only, Requires Bearer Token)

- `GET /inventory/list`  
  Get list of all inventory items.
- `POST /inventory/add`  
  Add a new item to inventory.
- `PUT /inventory/update`  
  Update an existing item.
- `PUT /inventory/restock`  
  Add stock to an item.
- `DELETE /inventory/delete?item_id={id}`  
  Delete an item by ID.

### Shop

- `GET /shop/list`  
  List all items available in shop.  
  **Query Parameters:**  
  - `category` (optional)  
  - `min_price` (optional)  
  - `max_price` (optional)  
  - `search` (optional, search by name/description)

### Order

- `POST /order/orders/new`  
  Place a new order (requires user authentication).
- `GET /order/orders/{order_id}`  
  Get details of a past order (requires user authentication).

---

## Authentication

Most endpoints require a Bearer token in the `Authorization` header. Obtain it from `/auth/login` or `/auth/admin/login`.

---

## Database Reset (for development)

Run:
```bash
python reset.py
```
in `club_task_3` to drop and recreate all tables.

---

## Notes

- All endpoints are defined in `club_task_3/auth/roles.py`, `club_task_3/inventory/inventory.py`, `club_task_3/shop/routes.py`, and `club_task_3/order/routes.py`.
- For full details, see the code: [GitHub Source](https://github.com/Sidharth0825/shoping)
