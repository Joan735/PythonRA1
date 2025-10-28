# Mini-CRM de Eventos

Una aplicación de **consola en Python** para gestionar **clientes, eventos y ventas** a partir de ficheros CSV.  

---

## Objetivo

Crear una herramienta que permita:  

- Gestionar clientes, eventos y ventas.  
- Leer y escribir CSV usando el módulo `csv`.  
- Aplicar programación orientada a objetos con clases como `Cliente`, `Evento` y `Venta`.  
- Trabajar con tipos de datos básicos y colecciones (`list`, `dict`, `set`, `tuple`).  
- Manejar fechas y rangos usando `datetime`.  
- Contar con un **menú interactivo en bucle** para facilitar la ejecución de tareas.  

---

## Requisitos funcionales mínimos

La aplicación debe incluir:

- **Menú principal** con opciones:  
  - Cargar CSV  
  - Listar tablas  
  - Alta de cliente  
  - Filtrar ventas por rango de fechas  
  - Métricas  
  - Exportar informe  
  - Salir  

- **Archivos CSV**: `clientes.csv`, `eventos.csv`, `ventas.csv` (ver formato en starter).  
- **POO**: Clases con métodos útiles, como `dias_hasta_evento()`.  
- **Fechas**: Parsear con `datetime.strptime` y calcular diferencias con `date.today()`.  
- **Colecciones**:  
  - Listas → tablas completas  
  - Diccionarios → indexados por ID  
  - Sets → categorías únicas  
  - Tuplas → resúmenes de datos  
- **Gestión de archivos**: Lectura robusta, guardado incremental y exportación de informes CSV.  

---

## TODO / Mínimos obligatorios

- `cargar_datos()`: leer `clientes.csv`, `eventos.csv`, `ventas.csv`.  
- `listar(tabla)`: mostrar tablas de forma legible.  
- `alta_cliente()`:  
  - Pedir datos por input  
  - Validar fecha (`YYYY-MM-DD`)  
  - Actualizar colecciones  
  - Guardar incremental en `data/clientes.csv`  
- `filtrar_ventas_por_rango()`: mostrar ventas entre dos fechas válidas.  
- `estadisticas()`:  
  - Ingresos totales  
  - Ingresos por evento (diccionario)  
  - Set de categorías existentes  
  - Días hasta el evento más próximo  
  - Tupla `(min, max, media)` de precios  
- `exportar_informe()`: generar `data/informe_resumen.csv` con totales por evento.  

---

## Clases y métodos

- `Cliente.antiguedad_dias() -> int`  
- `Evento.dias_hasta_evento() -> int`  
- Implementar `__str__` y `__repr__` para salidas legibles y amigables.  

---

## Validaciones

- Manejo de `FileNotFoundError` en CSV.  
- Validación básica de email.  
- Evitar colisión de IDs o generarlos automáticamente si es necesario.  

---

## Entregables

- Código fuente (starter adaptado).  
- Carpeta `data/` con CSV de prueba.  
- Archivo `informe_resumen.csv` generado.  

---

## Evaluación (orientativa)

| Criterio | Peso |
|----------|------|
| Menú / UX | 15 % |
| Lectura/escritura CSV | 20 % |
| Programación orientada a objetos | 20 % |
| Uso de datetime | 15 % |
| Colecciones y métricas | 15 % |
| Calidad del código | 15 % |

---

## Sugerencias

- Implementa primero el menú y la carga de datos.  
- Separa la E/S de CSV en funciones independientes.  
- Documenta con comentarios claros y nombres descriptivos.  
- Opcional: modulariza y añade tests con `pytest` para mejorar la nota.
