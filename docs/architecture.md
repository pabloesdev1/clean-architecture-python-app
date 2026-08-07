<!-- # APP
- Python

## Arquitectura
Clean Architencture

## Inicio de sesion:
![alt text](image.png)

### Presione el botón Authorize
#### user:       test@gmail.com
#### password:   test
 -->


# Arquitectura de la aplicación

Arquitectura basada en **Clean Architecture**, organizada en 4 capas. La regla principal: las dependencias siempre apuntan hacia adentro (Framework → Application → Domain), nunca al revés — Domain no conoce nada de las capas externas.

## 1. Domain

Contiene toda la lógica de negocio, sin dependencias externas (sin SQLAlchemy, sin FastAPI, sin nada de infraestructura):

- **Entities**: objetos con identidad propia (`PurchaseOrder`, `Product`, `User`)
- **Value Objects**: objetos sin identidad, definidos por su valor (`Quantity`)
- **Business Rules**: validaciones y reglas de negocio, encapsuladas dentro de las entidades
- **Domain Services**: lógica que cruza varios agregados (ej. `PurchaseOrderReceptionService`, que actualiza stock al recibir una orden)
- **Interfaces de repositorio**: contratos abstractos (`ABC`) que definen qué necesita el dominio de la persistencia, sin saber cómo se implementa

## 2. Application

Casos de uso del negocio — orquestan entidades y repositorios (vía sus interfaces), sin conocer detalles de infraestructura.

### Use cases

- Crear orden de compra
- Consultar órdenes de compra
- Agregar/quitar items de la orden de compra
- Aprobar orden de compra
- Recibir orden de compra
- Anular orden de compra

## 3. Infrastructure

Implementación técnica concreta de lo que el dominio necesita:

- Conexión a base de datos (Postgres)
- Modelos de persistencia (SQLAlchemy)
- Mappers (traducción entre modelos ORM y entidades de dominio)
- Configuración de base de datos
- Configuración de seguridad (hashing de contraseñas, JWT)
- Implementación de repositorios (SQLAlchemy), cumpliendo las interfaces definidas en Domain

## 4. Framework y API (Interface)

Expone la aplicación a los usuarios finales vía HTTP, usando FastAPI.

### Routes

- **Auth**: login y autenticación
- **Orders**: gestión de órdenes de compra

### Dependencies

- **get_db**: entrega una sesión de base de datos por request
- **get_current_user**: resuelve el usuario autenticado a partir del token JWT, y protege las rutas que la usan

### Router

API Router principal que agrupa las rutas de autenticación y de órdenes de compra.

# Diagrama de Arquitectura
![alt text](diagram.png)


# Estructura de directorios

```text
project/
├── app/
│   └── orders/
│       ├── application/
│       │   └── use_cases/
│       │       ├── add_line_to_purchase_order_use_case.py
│       │       ├── approve_purchase_order_use_case.py
│       │       ├── cancel_purchase_order_use_case.py
│       │       ├── create_purchase_order_use_case.py
│       │       └── receive_purchase_order_use_case.py
│       ├── domain/
│       │   ├── exceptions/
│       │   ├── models/
│       │   │   ├── value_objects/
│       │   │   │   └── quantity.py
│       │   │   ├── common.py
│       │   │   ├── product.py
│       │   │   ├── purchase_order.py
│       │   │   ├── purchase_order_line.py
│       │   │   ├── stock_movement.py
│       │   │   └── user.py
│       │   ├── services/
│       │   │   └── purchase_order_reception_service.py
│       │   ├── product_repository.py
│       │   └── purchase_order_repository.py
│       ├── infrastructure/
│       │   ├── mappers/
│       │   │   └── mappers.py
│       │   ├── models/
│       │   │   ├── common.py
│       │   │   ├── product.py
│       │   │   ├── purchase_order.py
│       │   │   ├── purchase_order_lines.py
│       │   │   ├── stock_movement.py
│       │   │   └── user.py
│       │   ├── repositories
│       │   ├── base.py
│       │   ├── database.py
│       │   └── security.py
│       └── interface/
│           └── api/
│               └── v1/
│                   ├── routes/
│                   │   ├── auth.py
│                   │   └── orders.py
│                   ├── dependencies.py
│                   └── router.py
├── scripts/
├── settings/
└── tests/
    └── orders/
        ├── application/
        │   └── use_cases/
        │       ├── test_add_line_to_purchase_order_use_case.py
        │       ├── test_approve_purchase_order_use_case.py
        │       ├── test_cancel_purchase_order_use_case.py
        │       ├── test_create_purchase_order_use_case.py
        │       └── test_receive_purchase_order_use_case.py
        └── domain/
            ├── models/
            │   ├── test_product.py
            │   ├── test_purchase_order.py
            │   ├── test_purchase_order_line.py
            │   ├── test_stock_movement.py
            │   └── test_user.py
            └── services/
                └── test_purchase_order_reception_service.py
```