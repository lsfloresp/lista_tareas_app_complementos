# Agenda Digital Interactiva (V2.0) - Luis Santiago Flores Piña

Este proyecto es una aplicación de escritorio profesional para la gestión de tareas (To-Do List), evolucionada en la **Semana 16** para integrar un sistema avanzado de **Manejo de Eventos** y una arquitectura de software más limpia (Clean Code).

## 📂 Arquitectura del Proyecto (Patrón por Capas)
El código sigue estrictamente la separación de responsabilidades para facilitar el mantenimiento y la escalabilidad:

- **`modelos/tarea.py`**: Define la entidad `Tarea` con atributos privados (`__`), Getters y Setters (@property), asegurando el encapsulamiento.
- **`servicios/tarea_servicio.py`**: Contiene la lógica de negocio, gestión de la lista de tareas y persistencia en memoria del estado del sistema.
- **`ui/app_tkinter.py`**: Gestiona la interfaz gráfica. En esta versión, se refactorizó el constructor (`__init__`) para delegar la creación de widgets y eventos a métodos organizadores independientes.
- **`main.py`**: Punto de entrada que inicializa la aplicación inyectando las dependencias necesarias.
- **`__init__.py`**: Archivos presentes en cada carpeta para asegurar que el proyecto sea reconocido como un paquete de Python profesional.

## 🛠️ Mejoras Técnicas (Semana 16)

### 1. Manejo de Eventos y Atajos de Teclado
Para optimizar la experiencia de usuario (UX) y cumplir con los requisitos de interactividad, se implementaron los siguientes eventos mediante `.bind()`:

| Acción | Atajo de Teclado | Tipo de Evento |
| :--- | :--- | :--- |
| **Añadir Tarea** | `Enter` (Return) | Ejecuta el registro desde cualquier campo. |
| **Marcar Completada** | Tecla `C` o `c` | Cambia el estado de la tarea seleccionada. |
| **Eliminar Tarea** | Tecla `Delete` | Elimina la tarea con cuadro de confirmación. |
| **Cerrar App** | Tecla `Escape` | Finaliza la ejecución del programa de forma limpia. |

### 2. Buenas Prácticas de Programación (POO)
* **Refactorización del Constructor**: Se eliminó la saturación de lógica en el `__init__`, moviendo la configuración a los métodos `_configurar_interfaz()` y `_configurar_eventos()`.
* **Eliminación de Lambdas**: Se sustituyeron las funciones anónimas por referencias directas a métodos manejadores, mejorando la legibilidad y el rastreo de errores.
* **Manejadores con Argumentos**: Los métodos de la UI ahora aceptan el parámetro opcional `event=None`, permitiendo que una misma función responda tanto a clics de botones como a pulsaciones de teclas.

### 3. Feedback Visual e Interfaz
* **Sistema de Colores**: Identificación visual por prioridad (Rojo: Alta, Amarillo: Media, Azul: Baja, Verde: Completada).
* **Confirmación de Acción**: Implementación de `messagebox.askyesno` para prevenir eliminaciones accidentales.

## 📦 Compilación y Ejecución
Para ejecutar el código fuente:
```bash
python main.py

Para generar el ejecutable independiente (vía PyInstaller):
```bash
 pyinstaller --clean --onefile --noconsole --name "TkMiApp" main.py