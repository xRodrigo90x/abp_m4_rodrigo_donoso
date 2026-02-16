# GIC: Gestor Inteligente de Clientes (SolutionTech) 🚀

Este proyecto es una plataforma de gestión de clientes desarrollada en **Python**, diseñada para la startup *SolutionTech*. El sistema resuelve la problemática de la gestión manual mediante una arquitectura basada en **Programación Orientada a Objetos (POO)**, permitiendo un manejo escalable, seguro y eficiente de los datos.

## 📋 Características Principales

* **Jerarquía de Clientes:** Implementación de herencia para diferenciar entre `ClienteRegular`, `ClientePremium` y `ClienteCorporativo`.
* **Validaciones Robustas:** Uso de expresiones regulares (Regex) para garantizar la integridad de correos electrónicos y teléfonos.
* **Persistencia de Datos:** Sistema de lectura y escritura en archivos **JSON** para mantener la información tras el cierre del programa.
* **Registro de Auditoría (Logging):** Seguimiento de operaciones (creación, edición, errores) en un archivo `.log` dedicado.
* **Manejo de Excepciones:** Estructura de control para prevenir cierres inesperados ante datos inválidos.

## 📂 Estructura del Proyecto

El proyecto sigue una estructura modular para facilitar el mantenimiento:



```text
GIC_SolutionTech/
│
├── src/                    # Paquete principal (Lógica de negocio)
│   ├── __init__.py         # Inicializador de paquete
│   ├── modelos.py          # Clases base y subclases (POO)
│   ├── gestor.py           # Manejo de archivos JSON y lógica de gestión
│   └── validaciones.py     # Lógica de validación y excepciones personalizadas
│
├── main.py                 # Punto de entrada de la aplicación
├── clientes.json           # Almacenamiento de datos persistentes
└── gestion_gic.log         # Registro histórico de actividad