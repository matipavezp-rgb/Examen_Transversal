#Examen Transversal

from typing import Dict, List, Optional, Tuple


def leer_opcion() -> int:
    validas = {1, 2, 3, 4, 5, 6}
    while True:
        s = input("Ingrese opción: ").strip()
        try:
            op = int(s)
        except Exception:
            print("Debe seleccionar una opción válida")
            continue
        if op not in validas:
            print("Debe seleccionar una opción válida")
            continue
        return op


def validar_no_espacios(t: str) -> bool:
    return t is not None and t.strip() != ""


def validar_clasificacion(c: str) -> bool:
    return c in {"E", "T", "M"}


def validar_multiplayer(s: str) -> Optional[bool]:
    x = (s or "").strip().lower()
    if x == "s":
        return True
    if x == "n":
        return False
    return None


def validar_precio(s: str) -> Optional[int]:
    try:
        p = int(s)
    except Exception:
        return None
    return p if p > 0 else None


def validar_stock(s: str) -> Optional[int]:
    try:
        x = int(s)
    except Exception:
        return None
    return x if x >= 0 else None


def leer_int_rango_no_negativo(msg_min: str, msg_max: str) -> Tuple[int, int]:
    while True:
        try:
            a = int(input(msg_min).strip())
            b = int(input(msg_max).strip())
            if a < 0 or b < 0 or a > b:
                print("Debe ingresar valores enteros")
                continue
            return a, b
        except Exception:
            print("Debe ingresar valores enteros")




def _key_exacta(dic: Dict[str, object], codigo: str) -> Optional[str]:
    c = (codigo or "").strip().upper()
    for k in dic.keys():
        if k.upper() == c:
            return k
    return None


def buscar_codigo(inventario: Dict[str, List], codigo: str) -> bool:
    return _key_exacta(inventario, codigo) is not None


def actualizar_precio(inventario: Dict[str, List], codigo: str, nuevo_precio: int) -> bool:
    if not buscar_codigo(inventario, codigo):
        return False
    k = _key_exacta(inventario, codigo)
    if k is None:
        return False
    inventario[k][0] = nuevo_precio
    return True


def eliminar_juego(juegos: Dict[str, List], inventario: Dict[str, List], codigo: str) -> bool:
    if not buscar_codigo(inventario, codigo):
        return False
    k = _key_exacta(inventario, codigo)
    if k is None:
        return False
    if k in juegos:
        del juegos[k]
    del inventario[k]
    return True


def agregar_juego(
    juegos: Dict[str, List],
    inventario: Dict[str, List],
    codigo: str,
    titulo: str,
    plataforma: str,
    genero: str,
    clasificacion: str,
    multiplayer: bool,
    editor: str,
    precio: int,
    stock: int,
) -> bool:
    c = (codigo or "").strip().upper()

 
    if _key_exacta(juegos, c) is not None or _key_exacta(inventario, c) is not None:
        return False

    juegos[c] = [titulo.strip(), plataforma.strip(), genero.strip(), clasificacion, multiplayer, editor.strip()]
    inventario[c] = [precio, stock]
    return True


def stock_plataforma(juegos: Dict[str, List], inventario: Dict[str, List], plataforma: str) -> None:
    p = (plataforma or "").strip().lower()
    total = 0

    for codigo, datos in juegos.items():

        if len(datos) >= 2 and str(datos[1]).strip().lower() == p:
            if codigo in inventario:
                total += int(inventario[codigo][1])

    print(f"El total de stock disponibles es: {total}")


def busqueda_precio(juegos: Dict[str, List], inventario: Dict[str, List], p_min: int, p_max: int) -> None:
    encontrados: List[Tuple[str, str]] = []  

    for codigo, (precio, stock) in inventario.items():
        if stock != 0 and p_min <= int(precio) <= p_max:
            titulo = juegos.get(codigo, [codigo])[0]
            encontrados.append((str(titulo), f"{titulo}--{codigo}"))

    encontrados.sort(key=lambda x: x[0].lower())

    if not encontrados:
        print("No hay juegos en ese rango de precios.")
        return

    lista = [x[1] for x in encontrados]
    print(f"Los juegos encontrados son: {lista}")



def mostrar_menu() -> None:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")


def main() -> None:

    juegos: Dict[str, List] = {}
    inventario: Dict[str, List] = {}

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(juegos, inventario, plataforma)

        elif opcion == 2:
            p_min, p_max = leer_int_rango_no_negativo("Ingrese precio mínimo: ", "Ingrese precio máximo: ")
            busqueda_precio(juegos, inventario, p_min, p_max)

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del juego: ").strip()
                nuevo_str = input("Ingrese nuevo precio: ").strip()

                try:
                    nuevo_precio = int(nuevo_str)
                except Exception:
                    nuevo_precio = -1

                if nuevo_precio <= 0:

                    ok = False
                else:
                    ok = actualizar_precio(inventario, codigo, nuevo_precio)

                print("Precio actualizado" if ok else "El código no existe")

                desea = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while desea not in {"s", "n"}:
                    desea = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if desea == 'n':
                    break

        elif opcion == 4:
            codigo = input("Ingrese código del juego: ").strip()
            titulo = input("Ingrese título: ").strip()
            plataforma = input("Ingrese plataforma: ").strip()
            genero = input("Ingrese género: ").strip()
            clasificacion = input("Ingrese clasificación: ").strip()
            mp_in = input("¿Es multiplayer? (s/n): ").strip()
            editor = input("Ingrese editor: ").strip()
            precio_in = input("Ingrese precio: ").strip()
            stock_in = input("Ingrese stock: ").strip()

            mp = validar_multiplayer(mp_in)
            precio = validar_precio(precio_in)
            stock = validar_stock(stock_in)

            codigo_ok = validar_no_espacios(codigo) and _key_exacta(juegos, codigo) is None and _key_exacta(inventario, codigo) is None
            ok = (
                codigo_ok
                and validar_no_espacios(titulo)
                and validar_no_espacios(plataforma)
                and validar_no_espacios(genero)
                and validar_clasificacion(clasificacion)
                and mp is not None
                and validar_no_espacios(editor)
                and precio is not None
                and stock is not None
            )

            if not ok:
                print("Dato inválido")
                continue

            agregado = agregar_juego(juegos, inventario, codigo, titulo, plataforma, genero, clasificacion, mp, editor, precio, stock)
            print("Juego agregado" if agregado else "El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del juego a eliminar: ").strip()
            ok = eliminar_juego(juegos, inventario, codigo)
            print("Juego eliminado" if ok else "El código no existe")

        else:
            print("Programa finalizado.")
            break


if __name__ == "__main__":
    main()