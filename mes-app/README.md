# MES Application

A simple Manufacturing Execution System (MES) application built with Flask and PostgreSQL, running in Docker.

## Prerequisites

- Docker
- Docker Compose

## Getting Started

1.  **Navigate to the application directory:**
    ```bash
    cd mes-app
    ```

2.  **Run the application:**
    ```bash
    docker-compose up --build
    ```
    The application will be available at `http://localhost:5000`.

## API Endpoints

The following API endpoints are available:

### Production Lines

-   `POST /production_lines`
    -   Description: Create a new production line.
    -   Request Body: `{"name": "Line 1"}`
    -   Response: `{"message": "Production line created successfully"}`

-   `GET /production_lines`
    -   Description: Get a list of all production lines.
    -   Response: `[{"id": 1, "name": "Line 1"}]`

### Products

-   `POST /products`
    -   Description: Create a new product.
    -   Request Body: `{"name": "Product A", "description": "A sample product"}`
    -   Response: `{"message": "Product created successfully"}`

-   `GET /products`
    -   Description: Get a list of all products.
    -   Response: `[{"id": 1, "name": "Product A", "description": "A sample product"}]`

### Work Orders

-   `POST /work_orders`
    -   Description: Create a new work order.
    -   Request Body: `{"product_id": 1, "production_line_id": 1, "quantity": 100}`
    -   Response: `{"message": "Work order created successfully"}`

-   `GET /work_orders`
    -   Description: Get a list of all work orders.
    -   Response: `[{"id": 1, "product_id": 1, "production_line_id": 1, "quantity": 100, "status": "pending"}]`

-   `GET /work_orders/<id>`
    -   Description: Get a single work order by ID.

-   `PUT /work_orders/<id>`
    -   Description: Update a work order.
    -   Request Body: `{"quantity": 150, "status": "in_progress"}`

-   `DELETE /work_orders/<id>`
    -   Description: Delete a work order.
