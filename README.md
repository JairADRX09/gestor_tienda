# Sistema de Inventario — Documentación del Código

## Descripción General

Sistema de terminal para gestionar el inventario de una tienda. Permite agregar, buscar, actualizar, filtrar por categoría y eliminar productos, con persistencia en JSON y validación de categorías mediante sets.

## Estructura del Código

El archivo `main.py` está organizado en secciones con comentarios visuales. Las funciones de utilidad (`cargar`, `guardar`, `generar_id`, `buscar_por_id_nombre`) son genéricas y reutilizables. Las funciones de negocio operan sobre un solo archivo de persistencia (`productos.json`).

## Flujo de Datos

```
menu() → agregar_producto() → generar_id() → guardar()
       → lista_productos() → cargar()
       → ver_stock() → cargar()
       → buscar_producto() → buscar_por_id_nombre() → cargar()
       → filtrar_por_categoria() → cargar()
       → actualizar_producto() → buscar_por_id_nombre() → cargar() → guardar()
       → eliminar_producto() → buscar_por_id_nombre() → cargar() → guardar()

Funciones de soporte:
  cargar(archivo) ← todas las funciones de negocio
  guardar(archivo, datos) ← agregar, actualizar, eliminar
  generar_id(datos) ← agregar_producto()
  buscar_por_id_nombre(productos, texto) ← buscar, actualizar, eliminar
  limpiar() ← todas las funciones de negocio + menu()
```

El flujo es unidireccional: el menú delega, cada función carga sus datos, opera, y guarda si hubo modificaciones.

## Módulos y Responsabilidades

### `cargar(archivo)`

Función genérica de lectura. Recibe un nombre de archivo y devuelve su contenido como diccionario. Maneja tres casos: archivo inexistente (devuelve `{}`), archivo corrupto (avisa y devuelve `{}`), archivo válido (devuelve el contenido).

**Quién la llama:** Todas las funciones de negocio.
**Qué devuelve:** `dict`

### `guardar(archivo, datos)`

Función genérica de escritura. Recibe nombre de archivo y diccionario, sobrescribe el contenido completo.

**Quién la llama:** `agregar_producto()`, `actualizar_producto()`, `eliminar_producto()`.
**Qué devuelve:** Nada.

### `generar_id(datos)`

Genera el siguiente ID secuencial como string. Si el diccionario está vacío, devuelve `"1"`. Si no, convierte las claves a enteros, toma el máximo y suma 1.

**Quién la llama:** `agregar_producto()`.
**Qué devuelve:** `str`

### `buscar_por_id_nombre(productos, texto)`

Búsqueda flexible: acepta un ID exacto o un fragmento de nombre (case-insensitive). Recorre todos los productos y devuelve el primero que coincida. Si no hay coincidencia, devuelve `None`.

**Quién la llama:** `buscar_producto()`, `actualizar_producto()`, `eliminar_producto()`.
**Qué devuelve:** `dict` o `None`

### `limpiar()`

Limpia la terminal detectando el sistema operativo.

**Quién la llama:** Todas las funciones de negocio al inicio + `menu()` después de cada acción.

### `agregar_producto()`

Pide nombre, categoría (validada contra el set `CATEGORIAS`), precio y stock. Valida cada input en orden y sale temprano si algo falla. Genera ID automático y guarda en JSON.

**Quién la llama:** `menu()`.

### `lista_productos()`

Carga y muestra todos los productos con todos sus campos. Valida que existan productos antes de imprimir.

**Quién la llama:** `menu()`.

### `ver_stock()`

Vista simplificada que muestra solo nombre y cantidad en stock de cada producto.

**Quién la llama:** `menu()`.

### `buscar_producto()`

Usa `buscar_por_id_nombre()` para encontrar un producto por ID o nombre parcial y muestra sus datos completos.

**Quién la llama:** `menu()`.

### `filtrar_por_categoria()`

Construye un set de categorías existentes en los productos actuales usando set comprehension, las muestra al usuario, y filtra los productos que coincidan con la categoría seleccionada.

**Quién la llama:** `menu()`.

### `actualizar_producto()`

Busca un producto por ID o nombre, ofrece tres opciones de actualización (precio, stock, categoría), valida el nuevo valor y guarda. Cada opción tiene su propia validación.

**Quién la llama:** `menu()`.

### `eliminar_producto()`

Busca un producto, pide confirmación y lo elimina del diccionario y del archivo.

**Quién la llama:** `menu()`.

### `menu()`

Loop principal. Muestra opciones, lee selección, delega. Espera ENTER después de cada acción y limpia pantalla.

## Persistencia

Un solo archivo JSON: `productos.json`. Cada producto es un objeto con ID como clave:

```json
{
    "1": {
        "id": "1",
        "nombre": "Arroz",
        "precio": 25.5,
        "stock": 100,
        "categoria": "alimentos"
    }
}
```

El archivo se lee completo y se escribe completo en cada operación.

## Limitaciones Conocidas y Deuda Técnica

- **Sin sistema de ventas.** El inventario no registra salidas de producto. Solo se puede reducir stock manualmente desde actualizar.
- **Categorías hardcodeadas como set.** Para agregar categorías hay que modificar el código fuente. Podrían moverse a un archivo de configuración.
- **Búsqueda devuelve solo el primer resultado.** Si dos productos coinciden con el texto, solo se muestra uno.
- **Lectura/escritura completa.** Funciona para inventarios pequeños. No escala a miles de productos.
- **ID redundante.** Se almacena como clave del diccionario y dentro del valor.
- **`filtrar_por_categoria()` no muestra mensaje si la categoría no tiene productos.** Simplemente no imprime nada.

## Mejoras Pendientes (para revisitar en fases futuras)

- Agregar sistema de ventas con historial de transacciones.
- Migrar persistencia a SQLite (Fase 3: semana 11).
- Mover categorías a archivo de configuración externo.
- Convertir a paquete con módulos separados (Fase 1: semana 6).
- Agregar exportación de inventario a CSV.