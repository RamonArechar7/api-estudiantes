# API de Gestión de Estudiantes

Esta es una API RESTful desarrollada con **Flask** y **SQLAlchemy** (SQLite) que permite gestionar la información de estudiantes (CRUD completo).

## 🚀 Requisitos Previos

- Python 3.x
- Entorno virtual (opcional pero recomendado)

## 🛠️ Instalación y Configuración

1. **Clonar o descargar** el repositorio.
2. **Crear e iniciar el entorno virtual** (opcional):
   ```bash
   python -m venv venv
   # En Windows:
   .\venv\Scripts\activate
   ```
3. **Instalar dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Ejecución de la Aplicación

Para iniciar el servidor de desarrollo:
```bash
python app.py
```
El servidor estará disponible en: `http://127.0.0.1:5000`

## 📖 Documentación de la API (Endpoints)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| **GET** | `/estudiantes` | Obtiene la lista completa de estudiantes. |
| **POST** | `/estudiantes` | Crea un nuevo estudiante. |
| **GET** | `/estudiantes/<id>` | Obtiene los detalles de un estudiante específico. |
| **PUT** | `/estudiantes/<id>` | Actualiza los datos de un estudiante específico. |
| **DELETE** | `/estudiantes/<id>` | Elimina un estudiante específico. |

### Ejemplo de JSON para POST/PUT:
```json
{
    "nombre": "Juan Pérez",
    "carrera": "Sistemas",
    "semestre": 5
}
```

## 🧪 Pruebas y Verificación

He incluido un script de prueba automatizado (`test_api.py`) que verifica todos los endpoints del sistema en secuencia.

Para ejecutar las pruebas:
```bash
python test_api.py
```

## 📸 Evidencias de Funcionamiento

En esta sección se deben adjuntar las capturas de pantalla o logs que demuestren el correcto funcionamiento de la aplicación.

### 1. Ejecución del Servidor
![Ejecucion de Servidor](img/cap1.png)

### 2. Prueba de Endpoint POST (Crear Estudiante)
![Crear Estudiante (POST)](img/cap2.png)

### 3. Prueba de Endpoint GET (Listar Estudiantes)
![Listar Estudiantes (GET)](img/cap3.png)

### 4. Prueba de Endpoint PUT (Actualizar Estudiante)
![Actualizar Estudiante (PUT)](img/cap4.png)

### 5. Prueba de Endpoint DELETE (Eliminar Estudiante)
![Eliminar Estudiante (DELETE)](img/cap5.png)

### 6. Resultado de Script de Pruebas (`test_api.py`)
![Resultado de Script de Pruebas (test_api.py)](img/cap6.png)

---
*Desarrollado para la asignatura de Aplicaciones Web y Servicios.*
