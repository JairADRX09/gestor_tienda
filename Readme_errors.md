# README Errors — Errores Cometidos y Correcciones

Registro de cada error cometido durante el desarrollo de `main.py`, cómo se detectó, por qué ocurrió y cómo se corrigió. El objetivo es no repetirlos.

---

## Error 1: `except:` desnudo (sin tipo de excepción)

**Versión con error:**
```python
try:
    precio = float(input("Precio: "))
    stock = int(input("Stock inicial: "))
except:
    print("❌ Datos inválidos")
```

**El problema:** `except:` sin especificar tipo atrapa todas las excepciones, incluyendo `KeyboardInterrupt` (Ctrl+C) y `SystemExit`. Si el usuario intenta salir del programa con Ctrl+C, en vez de salir ve "Datos inválidos".

**Corrección:**
```python
except ValueError:
    print("❌ Datos inválidos")
```

**Lección:** Siempre especificar el tipo de excepción. Solo capturar lo que esperas que falle. Este error ya se cometió en semana 2 y se repitió aquí en 3 funciones.

---

## Error 2: `raise` sin tipo de excepción (fuera de `except`)

**Versión con error:**
```python
if nuevo <= 0:
    raise
```

**El problema:** `raise` solo (sin tipo) solo funciona dentro de un bloque `except`, donde re-lanza la excepción actual. Fuera de `except`, lanza `RuntimeError` porque no hay excepción activa que re-lanzar.

**Corrección:**
```python
if nuevo <= 0:
    raise ValueError
```

**Lección:** `raise` solo = re-lanzar excepción existente. `raise ValueError` = lanzar una nueva. Este error también se cometió en semana 2.

---

## Error 3: `cargar()` sin manejo de JSON corrupto

**Versión con error:**
```python
def cargar(archivo):
    if not os.path.exists(archivo):
        return {}
    with open(archivo, "r", encoding="utf-8") as f:
        return json.load(f)
```

**El problema:** Si el archivo existe pero el JSON está mal formado (alguien lo editó a mano, se cortó la escritura), `json.load()` lanza `JSONDecodeError` y el programa crashea.

**Corrección:**
```python
def cargar(archivo):
    if not os.path.exists(archivo):
        return {}
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"\n[Aviso]: {archivo} corrupto, se reinicio")
        return {}
```

**Lección:** Ya se resolvió en semana 1 y semana 2. En semana 3 se olvidó. El patrón de `cargar()` con `try/except` debería ser automático.

---

## Error 4: Código muerto después del `try/except`

**Versión con error:**
```python
def cargar(archivo):
    if not os.path.exists(archivo):
        return {}
    try:
        with open(archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"\n[Aviso]: {archivo} corrupto, se reinicio")
        return {}

    with open(archivo, "r", encoding="utf-8") as f:  # ← código inalcanzable
        return json.load(f)
```

**El problema:** Al agregar el `try/except`, el bloque `with open` original quedó debajo. Como el `try` retorna en ambos caminos (éxito o excepción), ese código nunca se ejecuta. No crashea, pero es código basura que confunde al lector.

**Corrección:** Eliminar el bloque duplicado.

**Lección:** Cuando refactorizas, revisa que no quede código viejo colgando. Si agregas un `try/except` que envuelve algo, el original debe desaparecer.

---

## Error 5: Pedir categoría dos veces (la segunda como `int`)

**Versión con error:**
```python
categoria = input("Categoria: ").lower().strip()   # primera vez — string
if categoria not in CATEGORIAS:
    ...

try:
    precio = float(input("Precio: "))
    stock = int(input("Stock inicial: "))
    categoria = int(input("Categoria: "))           # segunda vez — int, sobrescribe
except ValueError:
```

**El problema:** La categoría se pide correctamente como string, se valida contra el set, y luego se sobrescribe con un `int()` dentro del `try`. Esto:
1. Le pide al usuario la categoría dos veces.
2. Convierte la segunda respuesta a `int`, que falla si escribe "alimentos".
3. Si el usuario escribe un número, la categoría queda como int en vez de string.

**Corrección:** Eliminar la tercera línea del `try`:
```python
try:
    precio = float(input("Precio: "))
    stock = int(input("Stock inicial: "))
except ValueError:
```

**Lección:** Al copiar y modificar código, revisar que no queden líneas duplicadas o conflictivas.

---

## Error 6: Categoría se pide y valida pero no se guarda en el diccionario

**Versión con error:**
```python
categoria = input("Categoría: ").lower().strip()
if categoria not in CATEGORIAS:
    ...

productos[nuevo_id] = {
    "id": nuevo_id,
    "nombre": nombre,
    "precio": precio,
    "stock": stock
    # falta "categoria": categoria
}
```

**El problema:** Se pide la categoría, se valida, pero nunca se agrega al diccionario del producto. El dato se pierde.

**Corrección:**
```python
productos[nuevo_id] = {
    "id": nuevo_id,
    "nombre": nombre,
    "precio": precio,
    "stock": stock,
    "categoria": categoria
}
```

**Lección:** Si pides un dato y lo validas, asegúrate de que llegue hasta donde se almacena. Seguir el dato mentalmente desde el input hasta el `guardar()`.

---

## Error 7: Validar nombre después de pedir categoría

**Versión con error:**
```python
nombre = input("Nombre del producto: ").strip()
categoria = input("Categoria: ").lower().strip()   # se pide antes de validar nombre
if not nombre:
    print("❌ Nombre inválido")
    return
```

**El problema:** Si el nombre está vacío, el usuario ya perdió tiempo escribiendo la categoría. La validación debe ocurrir inmediatamente después de pedir el dato.

**Corrección:**
```python
nombre = input("Nombre del producto: ").strip()
if not nombre:
    print("❌ Nombre inválido")
    return
categoria = input("Categoria: ").lower().strip()
```

**Lección:** Validar cada input justo después de recibirlo. No acumular inputs y validar después.

---

## Error 8: Stock 0 tratado como inválido

**Versión con error:**
```python
if nuevo <= 0:
    raise ValueError
```

**El problema:** Un stock de 0 es válido (producto agotado). La condición `<= 0` rechaza el 0.

**Corrección:**
```python
if nuevo < 0:
    raise ValueError
```

**Lección:** Pensar en los valores límite. 0 tiene significado distinto para precio (no tiene sentido) y stock (agotado, sí tiene sentido).

---

## Error 9: Clave con mayúscula inconsistente en `filtrar_por_categoria()`

**Versión con error:**
```python
categorias_existentes = {p["Categoria"] for p in productos.values()}  # "Categoria" con C
# ...
if p["Categoria"] == cat:  # "Categoria" con C
```

Pero el producto se guarda con `"categoria"` (minúscula):
```python
productos[nuevo_id] = { ..., "categoria": categoria }
```

**El problema:** `p["Categoria"]` lanza `KeyError` porque la clave real es `"categoria"`. Python distingue mayúsculas de minúsculas en claves de diccionario.

**Corrección:**
```python
categorias_existentes = {p["categoria"] for p in productos.values()}
if p["categoria"] == cat:
```

**Lección:** Las claves de diccionario son case-sensitive. Mantener una convención (todo minúscula) y no mezclar.

---

## Error 10: Función no incluida en el menú

**Versión con error:**
`filtrar_por_categoria()` existía como función pero no tenía opción en el menú para ser llamada.

**Corrección:** Agregar la opción al menú y ajustar la numeración.

**Lección:** Si creas una función, conéctala. Código que no se llama no existe funcionalmente.

---

## Error 11: Opción de menú sin implementar

**Versión con error:**
```python
print("3. Actualizar categoria")  # se muestra al usuario
# ...
else:                              # opción 3 cae aquí
    print("❌ Opción inválida")    # se trata como inválida
```

**El problema:** Se agregó la opción visual en el menú de `actualizar_producto()` pero no se implementó el `elif opcion == "3":`. El usuario ve que puede actualizar categoría pero al elegirla dice "opción inválida".

**Corrección:**
```python
elif opcion == "3":
    nueva_cat = input("Nueva categoria: ").lower().strip()
    if nueva_cat not in CATEGORIAS:
        print(f"❌ Opciones: {', '.join(CATEGORIAS)}")
        return
    producto["categoria"] = nueva_cat
```

**Lección:** Si muestras una opción, impleméntala. Probar cada opción del menú después de agregarla.

---

## Error 12: Typo en nombre de función

**Versión con error:**
```python
def filtar_por_categoria():  # falta la 'r' en "filtrar"
```

**El problema:** El nombre está mal escrito. No crashea si la llamada también tiene el typo, pero es una bomba de tiempo: si alguien intenta importar la función con el nombre correcto, falla.

**Corrección:**
```python
def filtrar_por_categoria():
```

**Lección:** Revisar nombres antes de dar por terminado. Los IDEs y linters detectan esto automáticamente — considerar usar uno.

---

## Patrones de Error Recurrentes

Errores que se repitieron desde semanas anteriores:

| Error | Semana 1 | Semana 2 | Semana 3 |
|-------|----------|----------|----------|
| `except:` desnudo | — | ✅ | ✅ |
| `raise` sin tipo | — | ✅ | ✅ |
| `cargar()` sin manejo de corrupto | ✅ (lo tenía) | ✅ (lo tenía) | ❌ (se olvidó) |
| Typos en variables/funciones | — | ✅ (`encontradoos`) | ✅ (`filtar`) |
| Claves inconsistentes | — | — | ✅ (`Categoria` vs `categoria`) |

**Conclusión:** Los errores de `except` y `raise` deberían ser automáticos a este punto. El patrón de `cargar()` con `try/except` debe copiarse como template, no reescribirse de memoria todavía.