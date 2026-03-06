# README Investigate — Recursos de Python Utilizados

Catálogo de cada recurso del lenguaje Python usado en `main.py`, con explicación de cómo funciona, dónde se usa en el código y para qué sirve.

---

## Librerías Importadas

### `json`

Librería estándar para trabajar con formato JSON.

**Dónde se usa:**
- `json.load(f)` en `cargar()` — Convierte texto JSON de un archivo a diccionario de Python.
- `json.dump(datos, f, indent=4, ensure_ascii=False)` en `guardar()` — Convierte diccionario a JSON y lo escribe en archivo.

**Parámetros relevantes:**
- `indent=4` — Formatea con 4 espacios de indentación.
- `ensure_ascii=False` — Permite caracteres especiales (ñ, acentos) sin escapar.

**Excepciones:**
- `json.JSONDecodeError` — Se lanza cuando el archivo contiene JSON mal formado. Se captura en `cargar()`.

### `os`

Librería estándar para interactuar con el sistema operativo.

**Dónde se usa:**
- `os.path.exists(archivo)` en `cargar()` — Verifica si un archivo existe. Devuelve `True` o `False`.
- `os.system(comando)` en `limpiar()` — Ejecuta un comando del sistema operativo en la terminal.
- `os.name` en `limpiar()` — Devuelve `"nt"` en Windows, `"posix"` en Linux/Mac.

---

## Variables

### Constantes

#### `PRODUCTOS_FILE`

```python
PRODUCTOS_FILE = "productos.json"
```

Nombre del archivo de persistencia. En mayúsculas por convención de constante.

#### `CATEGORIAS`

```python
CATEGORIAS = {"alimentos", "bebidas", "limpieza", "electrónica", "otro"}
```

Set (conjunto) con las categorías válidas. Se usa un set en vez de lista porque lo único que se necesita es verificar membresía (`in`), que en sets es O(1) vs O(n) en listas. Además, los sets no permiten duplicados, lo cual garantiza que cada categoría aparezca una sola vez.

### Variables Locales

#### `productos`

Diccionario cargado desde `productos.json`. Cada clave es un ID (string) y cada valor es un diccionario con los datos del producto. Es local en cada función.

#### `nombre`

String ingresado por el usuario con el nombre del producto. Se limpia con `.strip()`.

#### `categoria`

String con la categoría seleccionada. Se normaliza con `.lower().strip()` y se valida contra el set `CATEGORIAS`.

#### `precio`

Float con el precio del producto. Se convierte desde string con `float()`.

#### `stock`

Int con la cantidad en inventario. Se convierte desde string con `int()`.

#### `nuevo_id`

String generado por `generar_id()`. ID secuencial para el producto nuevo.

#### `texto`

String de búsqueda ingresado por el usuario. Se usa en `buscar_producto()`, `actualizar_producto()` y `eliminar_producto()`.

#### `producto`

Diccionario individual devuelto por `buscar_por_id_nombre()`. Contiene los datos de un producto específico o `None` si no se encontró.

#### `nuevo`, `nueva`

Valor nuevo para precio (float) o stock (int) en `actualizar_producto()`.

#### `nueva_cat`

String con la nueva categoría en `actualizar_producto()`. Se valida contra `CATEGORIAS`.

#### `ids`

Lista de enteros en `generar_id()`. Resultado de convertir las claves del diccionario a int con `map()`.

#### `p`

Variable de iteración en los loops `for p in productos.values()`. Cada `p` es un diccionario con los datos de un producto.

#### `v`

Variable de iteración en `ventas_totales()` (eliminada en versión final, pero existió en versiones anteriores).

#### `cat`

String con la categoría que el usuario quiere filtrar en `filtrar_por_categoria()`.

#### `categorias_existentes`

Set construido con set comprehension. Contiene solo las categorías que realmente tienen productos asignados.

```python
categorias_existentes = {p["categoria"] for p in productos.values()}
```

#### `id_prod`

String con el ID del producto a eliminar. Se extrae del diccionario del producto encontrado.

#### `confirm`

String con la respuesta de confirmación al eliminar. Se normaliza con `.lower()`.

#### `opcion`

String con la selección del usuario en el menú y en `actualizar_producto()`.

#### `i`

Entero de iteración generado por `enumerate()` cuando se usa en listas numeradas.

---

## Tipos de Datos Usados

### `str` (string)

Texto. IDs, nombres, categorías, inputs del usuario, claves de diccionarios, mensajes.

### `float`

Número decimal. Precios de productos.

### `int`

Número entero. Stock de productos, IDs al convertirlos para generar el siguiente.

### `list`

Lista ordenada. Se usa en `generar_id()` para materializar el resultado de `map()`.

### `dict`

Diccionario. Tipo central del programa. El archivo JSON se carga como diccionario. Cada producto es un diccionario con claves `"id"`, `"nombre"`, `"precio"`, `"stock"`, `"categoria"`.

### `set`

Conjunto no ordenado sin duplicados. `CATEGORIAS` es un set literal. `categorias_existentes` es un set construido con set comprehension.

**Diferencia clave con lista:**
- `"alimentos" in CATEGORIAS` — O(1), búsqueda por hash.
- `"alimentos" in ["alimentos", "bebidas", ...]` — O(n), recorre uno por uno.

Para verificar si un elemento existe, set es más eficiente. Para mantener orden o permitir duplicados, lista es mejor.

### `None`

Valor nulo. Lo devuelve `buscar_por_id_nombre()` cuando no hay coincidencia. Se usa para verificar con `if not producto`.

### `bool`

Booleano. Devuelto por `os.path.exists()`. Se usa implícitamente en `if not productos`.

---

## Funciones Built-in

### `print()`

Muestra texto en terminal.

**Dónde se usa:** En todo el programa.

### `input()`

Pausa y espera texto del usuario. Devuelve siempre string.

**Dónde se usa:** Para nombres, precios, stock, categorías, opciones, confirmaciones.

### `float()`

Convierte a número decimal. Lanza `ValueError` si no es convertible.

**Dónde se usa:** En `agregar_producto()` y `actualizar_producto()` para precios.

### `int()`

Convierte a entero. Lanza `ValueError` si no es convertible.

**Dónde se usa:** En `agregar_producto()` para stock. En `generar_id()` dentro de `map()`.

### `len()`

Devuelve cantidad de elementos de un iterable.

**Dónde se usa:** No explícitamente en la versión final, pero `map()` y `max()` operan sobre iterables que tienen longitud implícita.

### `max()`

Devuelve el valor más grande de un iterable.

```python
ids = list(map(int, datos.keys()))
return str(max(ids) + 1)
```

**Dónde se usa:** En `generar_id()` para encontrar el ID más alto.

### `str()`

Convierte a string.

**Dónde se usa:** En `generar_id()` para convertir el nuevo ID de int a string.

### `map(funcion, iterable)`

Aplica una función a cada elemento. Devuelve un iterador lazy.

```python
ids = list(map(int, datos.keys()))
```

Convierte cada clave (string) a entero. Se envuelve en `list()` porque `map()` no devuelve lista directamente.

**Dónde se usa:** En `generar_id()`.

### `list()`

Convierte un iterable a lista.

**Dónde se usa:** En `generar_id()` para materializar `map()`.

### `open()`

Abre un archivo. Con `with` para cierre automático.

**Parámetros:**
- `'r'` — Lectura.
- `'w'` — Escritura (sobrescribe).
- `encoding='utf-8'` — Soporte de caracteres especiales.

**Dónde se usa:** En `cargar()` y `guardar()`.

---

## Métodos de String

### `.strip()`

Elimina espacios al inicio y final.

**Dónde se usa:** Al recibir nombre del producto y categoría.

### `.lower()`

Convierte a minúsculas.

**Dónde se usa:** En `buscar_por_id_nombre()` para búsqueda case-insensitive. En `agregar_producto()` para normalizar categoría. En `eliminar_producto()` para confirmación.

### `.join(iterable)`

Une los elementos de un iterable con el string como separador.

```python
', '.join(CATEGORIAS)
```

Convierte el set `{"alimentos", "bebidas", ...}` en el string `"alimentos, bebidas, ..."`.

**Dónde se usa:** En `agregar_producto()`, `actualizar_producto()`, y `filtrar_por_categoria()` para mostrar opciones de categoría.

---

## Métodos de Diccionario

### `.values()`

Devuelve los valores del diccionario como vista iterable.

```python
for p in productos.values():
```

**Dónde se usa:** En `lista_productos()`, `ver_stock()`, `buscar_por_id_nombre()`, `filtrar_por_categoria()`.

### `.keys()`

Devuelve las claves del diccionario como vista iterable.

**Dónde se usa:** En `generar_id()` para obtener todos los IDs.

### `.get(clave, valor_por_defecto)`

Busca una clave sin lanzar `KeyError` si no existe.

**Dónde se usa:** No se usa en la versión final (se usaba en versiones con ventas).

---

## Sets — Operaciones Usadas

### Creación literal

```python
CATEGORIAS = {"alimentos", "bebidas", "limpieza", "electrónica", "otro"}
```

Las llaves `{}` con elementos crean un set. Sin elementos (`{}`) crea un diccionario vacío — para un set vacío se usa `set()`.

### Set comprehension

```python
categorias_existentes = {p["categoria"] for p in productos.values()}
```

Crea un set nuevo iterando sobre los productos y extrayendo la categoría de cada uno. Si varios productos tienen la misma categoría, solo aparece una vez (propiedad de set: sin duplicados).

**Dónde se usa:** En `filtrar_por_categoria()`.

### Operador `in` con sets

```python
if categoria not in CATEGORIAS:
```

Verifica membresía. En sets esto es O(1) porque usa hash table internamente. En listas sería O(n).

**Dónde se usa:** En `agregar_producto()` y `actualizar_producto()` para validar categoría.

---

## Estructuras de Control

### `if / elif / else`

Ejecuta bloques según condiciones.

**Dónde se usa:**
- En `menu()` para delegar opciones.
- En `actualizar_producto()` para elegir qué campo actualizar.
- En validaciones de inputs a lo largo del programa.

### `while True` + `break`

Loop infinito hasta `break`.

**Dónde se usa:** En `menu()` como loop principal.

### `for ... in ...`

Recorre cada elemento de un iterable.

**Dónde se usa:** En `lista_productos()`, `ver_stock()`, `buscar_por_id_nombre()`, `filtrar_por_categoria()`.

### `return`

Sale de una función. Sin valor como salida temprana por error. Con valor para devolver datos.

**Dónde se usa:** En `cargar()`, `generar_id()`, `buscar_por_id_nombre()` con valor. En funciones de negocio sin valor como early return.

---

## Manejo de Errores

### `try / except`

Captura excepciones para evitar que el programa crashee.

**Excepciones capturadas:**

- `ValueError` — Cuando `float()` o `int()` reciben input no numérico. En `agregar_producto()` y `actualizar_producto()`.
- `json.JSONDecodeError` — JSON corrupto. En `cargar()`.
- `IOError` — Error de lectura de archivo. En `cargar()`.

### `raise ValueError`

Lanza manualmente una excepción para que el `except` la capture.

```python
if nuevo <= 0:
    raise ValueError
```

Se usa cuando la validación no es de tipo (el `float()` no falla) sino de rango (el valor es número pero no es válido). Al lanzar `ValueError`, el flujo salta al `except ValueError` que ya existe.

**Dónde se usa:** En `actualizar_producto()` para precio y stock inválidos.

---

## Palabras Clave de Python

### `del`

Elimina una clave de un diccionario.

```python
del productos[id_prod]
```

**Dónde se usa:** En `eliminar_producto()`.

### `with`

Gestor de contexto para manejo seguro de recursos.

**Dónde se usa:** En `cargar()` y `guardar()` para archivos.

### `if __name__ == "__main__":`

Verifica si el archivo se ejecuta directamente (no como módulo importado).

### `in` / `not in`

Operador de membresía. Verifica existencia en un iterable.

```python
if categoria not in CATEGORIAS:    # membresía en set — O(1)
if texto in p["nombre"].lower():   # substring en string — O(n)
```

**Dónde se usa:** En validaciones de categoría y en búsqueda de productos.

### `None`

Valor nulo. Se devuelve cuando `buscar_por_id_nombre()` no encuentra coincidencia.

---

## F-strings

```python
f"ID: {p['id']}"
f"❌ Categoría inválida. Opciones: {', '.join(CATEGORIAS)}"
```

Strings formateados. Permiten insertar expresiones Python dentro de `{}`. Incluso se puede llamar a métodos como `.join()` directamente dentro de las llaves.

**Dónde se usa:** En todo el programa.

---

## Operadores

### Comparación

| Operador | Ejemplo en el código |
|----------|---------------------|
| `==` | `opcion == "1"`, `p["id"] == texto` |
| `!=` | `confirm != "s"` |
| `<=` | `precio <= 0` |
| `<` | `nuevo < 0` (stock puede ser 0, precio no) |

### Aritméticos

| Operador | Uso en el código |
|----------|-----------------|
| `+` | `max(ids) + 1` en `generar_id()` |
| `-` | (no se usa directamente en la versión final) |
| `*` | `"-" * 25` para crear línea separadora |

### Operador de multiplicación de strings

```python
print("-" * 25)
```

Repite el string 25 veces. Produce `"-------------------------"`. Es un atajo para crear líneas separadoras visuales.