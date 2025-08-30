# Ejercicio 3 interactivo: Inventario con Builder (reportes), Proxy (acceso admin) y Command (deshacer)
# Estilo simple, de estudiante, con menú en consola.

# -------------------- MODELO --------------------
class Inventario:
    def __init__(self):
        # sku -> {"nombre": str, "cantidad": int, "precio": float}
        self.items = {}

    def agregar_item(self, sku, nombre, cantidad, precio):
        if sku not in self.items:
            self.items[sku] = {"nombre": nombre, "cantidad": 0, "precio": float(precio)}
        self.items[sku]["cantidad"] += int(cantidad)

    def agregar_stock(self, sku, cantidad):
        if sku in self.items:
            self.items[sku]["cantidad"] += int(cantidad)

    def quitar_stock(self, sku, cantidad):
        if sku in self.items:
            self.items[sku]["cantidad"] = max(0, self.items[sku]["cantidad"] - int(cantidad))

    def cambiar_precio(self, sku, nuevo_precio):
        if sku in self.items:
            self.items[sku]["precio"] = float(nuevo_precio)

    def eliminar_item(self, sku):
        if sku in self.items:
            del self.items[sku]

    def listar(self):
        return self.items

    def imprimir(self):
        print("\n--- INVENTARIO ---")
        if not self.items:
            print("(vacío)")
            return
        for sku, d in self.items.items():
            print(f"{sku} | {d['nombre']} | cant={d['cantidad']} | precio=${d['precio']:.2f}")
        print("------------------\n")


# -------------------- COMMAND + UNDO --------------------
class Command:
    def ejecutar(self): pass
    def deshacer(self): pass

class CmdAgregarStock(Command):
    def __init__(self, inv, sku, cant):
        self.inv, self.sku, self.cant = inv, sku, int(cant)
    def ejecutar(self): self.inv.agregar_stock(self.sku, self.cant)
    def deshacer(self): self.inv.quitar_stock(self.sku, self.cant)

class CmdQuitarStock(Command):
    def __init__(self, inv, sku, cant):
        self.inv, self.sku, self.cant = inv, sku, int(cant)
    def ejecutar(self): self.inv.quitar_stock(self.sku, self.cant)
    def deshacer(self): self.inv.agregar_stock(self.sku, self.cant)

class GestorComandos:
    def __init__(self):
        self.historial = []
    def hacer(self, cmd):
        cmd.ejecutar()
        self.historial.append(cmd)
    def deshacer(self):
        if self.historial:
            ultimo = self.historial.pop()
            ultimo.deshacer()
            print("→ Operación deshecha.")
        else:
            print("No hay nada para deshacer.")


# -------------------- PROXY (acceso admin) --------------------
class InventarioAdminProxy:
    def __init__(self, inventario, es_admin=False):
        self.inv = inventario
        self.es_admin = es_admin

    def cambiar_precio(self, sku, nuevo_precio):
        if not self.es_admin:
            raise PermissionError("Acceso denegado: se necesita rol ADMIN para cambiar precios.")
        self.inv.cambiar_precio(sku, nuevo_precio)

    def eliminar_item(self, sku):
        if not self.es_admin:
            raise PermissionError("Acceso denegado: se necesita rol ADMIN para eliminar items.")
        self.inv.eliminar_item(sku)


# -------------------- BUILDER (reportes personalizados) --------------------
class ReporteInventarioBuilder:
    def __init__(self, inventario):
        self.inv = inventario
        self._titulo = "Reporte de Inventario"
        self._filtrar_bajo_stock = False
        self._umbral = 5
        self._incluir_total = False

    def con_titulo(self, titulo):
        if titulo.strip():
            self._titulo = titulo.strip()
        return self

    def solo_bajo_stock(self, umbral=5):
        self._filtrar_bajo_stock = True
        self._umbral = int(umbral)
        return self

    def incluir_total_valorizado(self, incluir=True):
        self._incluir_total = bool(incluir)
        return self

    def build(self):
        lineas = [self._titulo, "-" * len(self._titulo)]
        total_valor = 0.0
        for sku, d in self.inv.listar().items():
            cant = d["cantidad"]
            if self._filtrar_bajo_stock and cant >= self._umbral:
                continue  # si piden "solo bajo stock", omitimos los que no son bajos
            linea = f"{sku} | {d['nombre']} | cant={cant} | precio=${d['precio']:.2f}"
            lineas.append(linea)
            total_valor += cant * d["precio"]
        if self._incluir_total:
            lineas.append("-")
            lineas.append(f"Valor total del inventario: ${total_valor:.2f}")
        return "\n".join(lineas)


# -------------------- MENÚ INTERACTIVO --------------------
def leer_int(msg, default=None):
    try:
        t = input(msg).strip()
        if t == "" and default is not None:
            return default
        return int(t)
    except:
        print("Entrada inválida.")
        return default

def leer_float(msg, default=None):
    try:
        t = input(msg).strip()
        if t == "" and default is not None:
            return default
        return float(t)
    except:
        print("Entrada inválida.")
        return default

def main():
    inv = Inventario()
    gestor = GestorComandos()

    # datos de ejemplo
    inv.agregar_item("SKU01", "Teclado", 10, 15.0)
    inv.agregar_item("SKU02", "Mouse", 3, 8.5)
    inv.agregar_item("SKU03", "Monitor", 5, 120.0)

    while True:
        print("MENÚ")
        print("1) Listar inventario")
        print("2) Agregar stock (Command)")
        print("3) Quitar stock (Command)")
        print("4) Deshacer última operación")
        print("5) Cambiar precio (Proxy requiere ADMIN)")
        print("6) Generar reporte personalizado (Builder)")
        print("7) Salir")
        op = input("Elige una opción: ").strip()

        if op == "1":
            inv.imprimir()

        elif op == "2":
            sku = input("SKU: ").strip()
            cant = leer_int("Cantidad a agregar: ", 0)
            if sku and cant and sku in inv.listar():
                gestor.hacer(CmdAgregarStock(inv, sku, cant))
                print("→ Stock agregado.")
            else:
                print("Datos inválidos o SKU no existe.")

        elif op == "3":
            sku = input("SKU: ").strip()
            cant = leer_int("Cantidad a quitar: ", 0)
            if sku and cant and sku in inv.listar():
                gestor.hacer(CmdQuitarStock(inv, sku, cant))
                print("→ Stock quitado.")
            else:
                print("Datos inválidos o SKU no existe.")

        elif op == "4":
            gestor.deshacer()

        elif op == "5":
            rol = input("Rol (admin/user): ").strip().lower()
            proxy = InventarioAdminProxy(inv, es_admin=(rol == "admin"))
            sku = input("SKU: ").strip()
            nuevo = leer_float("Nuevo precio: ", None)
            if sku in inv.listar() and nuevo is not None:
                try:
                    proxy.cambiar_precio(sku, nuevo)
                    print("→ Precio actualizado.")
                except PermissionError as e:
                    print(e)
            else:
                print("Datos inválidos.")

        elif op == "6":
            # Builder interactivo de reportes personalizados
            titulo = input("Título del reporte (enter para 'Reporte de Inventario'): ")
            filtrar = input("¿Mostrar SOLO bajo stock? (s/n): ").strip().lower()
            umbral = 5
            if filtrar == "s":
                u = leer_int("Umbral bajo stock (por defecto 5): ", 5)
                if isinstance(u, int):
                    umbral = u
            incluir_total = input("¿Incluir valor total del inventario? (s/n): ").strip().lower()

            builder = ReporteInventarioBuilder(inv).con_titulo(titulo)
            if filtrar == "s":
                builder.solo_bajo_stock(umbral=umbral)
            if incluir_total == "s":
                builder.incluir_total_valorizado(True)

            reporte = builder.build()
            print("\n" + reporte + "\n")

        elif op == "7":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()