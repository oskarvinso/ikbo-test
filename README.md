# Sistema de Solicitudes de Productos y Ofertas

## Introducción

Muy Buenos días ingeniero Andres Luque le presento esta solución como respuesta a la prueba técnica para el cargo de Líder de Desarrollo.

Para este ejercicio decidí desarrollar un sistema básico de gestión de solicitudes de productos entre clientes y proveedores, donde un cliente puede crear una solicitud, los proveedores pueden responder con ofertas y posteriormente el cliente tiene la posibilidad de aceptar, rechazar o realizar una contraoferta.

Aunque el alcance de la prueba es relativamente pequeño, traté de diseñar la solución como si se tratara de un proyecto real, aplicando principios de arquitectura limpia, separación de responsabilidades, seguridad y buenas prácticas de desarrollo.

---

# Arquitectura

La solución está dividida en dos aplicaciones independientes:

- Frontend desarrollado en React.
- Backend desarrollado en Flask exponiendo una API REST.

La comunicación entre ambos componentes se realiza mediante HTTP utilizando JSON.

```
React
    │
REST API
    │
Controllers
    │
Services
    │
Repositories
    │
PostgreSQL
```

Esta arquitectura me permite mantener desacopladas las responsabilidades de presentación y lógica de negocio, facilitando el mantenimiento y futuras ampliaciones del sistema.

---

# Tecnologías utilizadas

## Backend

- Python 3.12
- Flask
- Flask-JWT-Extended
- SQLAlchemy
- PostgreSQL

## Frontend

- React
- Vite
- Material UI
- Axios

## Infraestructura

- Docker
- Docker Compose

---

# Modelo de datos

El sistema está compuesto por cuatro entidades principales:

| Modelo | Descripción |
|---------|-------------|
| User | Representa clientes, proveedores y administradores. |
| ProductRequest | Solicitudes creadas por los clientes. |
| Offer | Ofertas realizadas por los proveedores. |
| CounterOffer | Contraofertas realizadas por el cliente durante la negociación. |

---

# Flujo del negocio

El flujo implementado es bastante sencillo:

1. El cliente crea una solicitud de producto.
2. La solicitud queda disponible para los proveedores.
3. Un proveedor realiza una oferta.
4. El cliente puede aceptar, rechazar o realizar una contraoferta.
5. Si ambas partes llegan a un acuerdo, la solicitud cambia a estado Cerrada.

Este flujo puede ampliarse fácilmente para soportar múltiples rondas de negociación o más reglas de negocio.

---

# Endpoints principales

## Autenticación

- POST /api/auth/register
- POST /api/auth/login
- GET /api/auth/profile

## Solicitudes

- POST /api/requests
- GET /api/requests
- GET /api/requests/{id}
- PUT /api/requests/{id}
- DELETE /api/requests/{id}

## Ofertas

- POST /api/offers
- GET /api/offers
- GET /api/offers/{id}
- POST /api/offers/{id}/accept
- POST /api/offers/{id}/reject
- POST /api/offers/{id}/counter

---

# Ejecución con Docker

Para levantar todo el proyecto simplemente ejecutar:

```bash
docker-compose up --build
```

Servicios disponibles:

Frontend:
http://localhost:3000

Backend:
http://localhost:5000

PostgreSQL:
localhost:5432

---

# Ejecución en desarrollo

## Backend

```bash
cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

flask db init

flask db migrate -m "Initial migration"

flask db upgrade

python run.py
```

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

# Pruebas

Para ejecutar las pruebas del backend:

```bash
cd backend

pytest
```

---

# Roles implementados

El sistema contempla tres tipos de usuario:

**CLIENT**

- Crear solicitudes.
- Editar solicitudes.
- Eliminar solicitudes.
- Aceptar ofertas.
- Rechazar ofertas.
- Realizar contraofertas.

**SUPPLIER**

- Consultar solicitudes abiertas.
- Crear ofertas.

**ADMIN**

- Acceso completo al sistema.

---

# Justificación de las decisiones técnicas

Decidí utilizar React para el frontend y Flask para el backend porque considero que es una combinación bastante flexible, ligera y fácil de mantener. La separación entre ambas aplicaciones permite que cada una pueda evolucionar de forma independiente y facilita futuras integraciones con aplicaciones móviles o servicios externos.

Para organizar el backend utilicé una arquitectura por capas (Controllers, Services y Repositories), ya que ayuda a mantener la lógica de negocio separada del acceso a datos y hace que el código sea más limpio, reutilizable y fácil de probar.

En cuanto a la seguridad, implementé autenticación mediante JWT utilizando Flask-JWT-Extended. De esta manera las sesiones permanecen sin estado y cada petición protegida valida el token del usuario.

También implementé control de roles para diferenciar clientes, proveedores y administradores, asegurando que cada uno únicamente pueda realizar las operaciones que le corresponden.

Pensando en una futura escalabilidad, esta arquitectura permite desplegar varias instancias del backend detrás de un balanceador de carga, separar la base de datos en un servidor dedicado o incluso migrar algunos módulos hacia microservicios si el crecimiento del negocio así lo requiere.

---

# Gestión del equipo

Si tuviera que liderar este proyecto con un equipo de dos o tres desarrolladores, trabajaría con sprints de una o dos semanas utilizando Scrum.

Al inicio de cada sprint definiría historias de usuario claras y dividiría el trabajo en tareas pequeñas para facilitar el seguimiento.

Por ejemplo:

- Autenticación.
- Gestión de usuarios.
- Solicitudes.
- Ofertas.
- Frontend.
- Pruebas.

Cada desarrollador tendría una responsabilidad principal, aunque fomentaría revisiones cruzadas para compartir conocimiento y evitar dependencias entre personas.

Para el control del código utilizaría Git con Pull Requests obligatorios antes de integrar cambios a la rama principal. Cada Pull Request debería incluir pruebas, revisión de otro desarrollador y validaciones de calidad.

Implementaría un pipeline de Integración Continua que ejecutara automáticamente las pruebas unitarias, verificaciones de calidad y construcción del proyecto antes de permitir un merge.

Finalmente, considero que un líder técnico no solamente debe escribir código. También debe facilitar la comunicación del equipo, ayudar en la toma de decisiones técnicas, mantener una arquitectura consistente y procurar que las soluciones implementadas respondan realmente a las necesidades del negocio.