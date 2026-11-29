import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

import crud
import graficos
import seeder
from factory import TIPOS
from validacion import FORMATO_FECHA


COLOR_FONDO = "#f3f5f9"
COLOR_SUPERFICIE = "#ffffff"
COLOR_PRIMARIO = "#2f6feb"
COLOR_PRIMARIO_HOVER = "#2457c2"
COLOR_EXITO = "#2eb872"
COLOR_PELIGRO = "#e04e4e"
COLOR_TEXTO = "#1f2937"
COLOR_TEXTO_SUAVE = "#6b7280"
COLOR_BORDE = "#e5e7eb"

FUENTE_BASE = ("Segoe UI", 10)
FUENTE_TITULO = ("Segoe UI Semibold", 16)
FUENTE_SUBTITULO = ("Segoe UI Semibold", 11)


def configurar_estilos(raiz):
    raiz.configure(bg=COLOR_FONDO)
    estilo = ttk.Style(raiz)
    try:
        estilo.theme_use("clam")
    except tk.TclError:
        pass

    estilo.configure(".", background=COLOR_FONDO, foreground=COLOR_TEXTO, font=FUENTE_BASE)
    estilo.configure("TFrame", background=COLOR_FONDO)
    estilo.configure("Superficie.TFrame", background=COLOR_SUPERFICIE)
    estilo.configure("Encabezado.TFrame", background=COLOR_PRIMARIO)

    estilo.configure("TLabel", background=COLOR_FONDO, foreground=COLOR_TEXTO, font=FUENTE_BASE)
    estilo.configure("Superficie.TLabel", background=COLOR_SUPERFICIE, foreground=COLOR_TEXTO)
    estilo.configure("Titulo.TLabel", background=COLOR_PRIMARIO, foreground="white", font=FUENTE_TITULO)
    estilo.configure("Subtitulo.TLabel", background=COLOR_PRIMARIO, foreground="#dbe7ff", font=FUENTE_BASE)
    estilo.configure("Seccion.TLabel", background=COLOR_SUPERFICIE, foreground=COLOR_TEXTO, font=FUENTE_SUBTITULO)
    estilo.configure("Suave.TLabel", background=COLOR_SUPERFICIE, foreground=COLOR_TEXTO_SUAVE)

    estilo.configure("Tarjeta.TLabelframe", background=COLOR_SUPERFICIE, borderwidth=0, relief="flat")
    estilo.configure("Tarjeta.TLabelframe.Label", background=COLOR_SUPERFICIE,
                     foreground=COLOR_PRIMARIO, font=FUENTE_SUBTITULO)

    estilo.configure("TEntry", fieldbackground="white", background="white",
                     bordercolor=COLOR_BORDE, lightcolor=COLOR_BORDE, darkcolor=COLOR_BORDE, padding=6)
    estilo.configure("TCombobox", fieldbackground="white", background="white", padding=4)

    estilo.configure("TButton", background=COLOR_PRIMARIO, foreground="white",
                     padding=(14, 8), borderwidth=0, font=("Segoe UI Semibold", 10))
    estilo.map("TButton",
               background=[("active", COLOR_PRIMARIO_HOVER), ("disabled", "#9bb4e8")],
               foreground=[("disabled", "#eef2fb")])

    estilo.configure("Exito.TButton", background=COLOR_EXITO)
    estilo.map("Exito.TButton", background=[("active", "#249a5d")])

    estilo.configure("Peligro.TButton", background=COLOR_PELIGRO)
    estilo.map("Peligro.TButton", background=[("active", "#b83b3b")])

    estilo.configure("Secundario.TButton", background="#e9eef7", foreground=COLOR_TEXTO)
    estilo.map("Secundario.TButton", background=[("active", "#d7dfef")])

    estilo.configure("TNotebook", background=COLOR_FONDO, borderwidth=0)
    estilo.configure("TNotebook.Tab", padding=(18, 10), background="#e9eef7",
                     foreground=COLOR_TEXTO, font=("Segoe UI Semibold", 10))
    estilo.map("TNotebook.Tab",
               background=[("selected", COLOR_SUPERFICIE)],
               foreground=[("selected", COLOR_PRIMARIO)])

    estilo.configure("Treeview",
                     background=COLOR_SUPERFICIE, fieldbackground=COLOR_SUPERFICIE,
                     foreground=COLOR_TEXTO, rowheight=28, borderwidth=0, font=FUENTE_BASE)
    estilo.configure("Treeview.Heading",
                     background="#eef2fb", foreground=COLOR_PRIMARIO,
                     font=("Segoe UI Semibold", 10), padding=6, borderwidth=0)
    estilo.map("Treeview", background=[("selected", "#dbe7ff")],
               foreground=[("selected", COLOR_TEXTO)])


class Aplicacion(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Arriendo de Equipamiento Deportivo")
        self.geometry("1150x680")
        self.minsize(980, 600)
        configurar_estilos(self)

        encabezado = ttk.Frame(self, style="Encabezado.TFrame", padding=(20, 14))
        encabezado.pack(fill="x")
        ttk.Label(encabezado, text="Arriendo Deportivo", style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(encabezado,
                  text="Gestión de categorías, equipos, clientes y arriendos",
                  style="Subtitulo.TLabel").pack(anchor="w")

        cuaderno = ttk.Notebook(self)
        cuaderno.pack(fill="both", expand=True, padx=16, pady=(12, 16))

        self.pestania_categorias = PestaniaCategorias(cuaderno)
        self.pestania_equipos = PestaniaEquipos(cuaderno)
        self.pestania_clientes = PestaniaClientes(cuaderno)
        self.pestania_arriendos = PestaniaArriendos(cuaderno)
        self.pestania_reportes = PestaniaReportes(cuaderno)

        cuaderno.add(self.pestania_categorias, text="  Categorías  ")
        cuaderno.add(self.pestania_equipos, text="  Equipos  ")
        cuaderno.add(self.pestania_clientes, text="  Clientes  ")
        cuaderno.add(self.pestania_arriendos, text="  Arriendos  ")
        cuaderno.add(self.pestania_reportes, text="  Reportes  ")


def _mostrar_resultado(ok, mensaje):
    if ok:
        messagebox.showinfo("Operación exitosa", mensaje)
    else:
        messagebox.showerror("Operación rechazada", mensaje)


def _crear_tabla(contenedor, columnas, anchos=None):
    marco = ttk.Frame(contenedor, style="Superficie.TFrame", padding=(1, 1))
    tabla = ttk.Treeview(marco, columns=columnas, show="headings", height=12)
    for i, columna in enumerate(columnas):
        tabla.heading(columna, text=columna)
        ancho = anchos[i] if anchos and i < len(anchos) else 110
        tabla.column(columna, width=ancho, anchor="center")
    barra = ttk.Scrollbar(marco, orient="vertical", command=tabla.yview)
    tabla.configure(yscrollcommand=barra.set)
    tabla.pack(side="left", fill="both", expand=True)
    barra.pack(side="right", fill="y")
    return marco, tabla


def _llenar_tabla(tabla, filas):
    tabla.delete(*tabla.get_children())
    for i, fila in enumerate(filas):
        tag = "par" if i % 2 == 0 else "impar"
        tabla.insert("", "end", values=fila, tags=(tag,))
    tabla.tag_configure("par", background=COLOR_SUPERFICIE)
    tabla.tag_configure("impar", background="#f7f9fc")


def _etiqueta_campo(padre, texto, fila, columna=0):
    ttk.Label(padre, text=texto, style="Superficie.TLabel").grid(
        row=fila, column=columna, sticky="w", padx=6, pady=(6, 2))


class PestaniaBase(ttk.Frame):
    def __init__(self, maestro):
        super().__init__(maestro)
        self.configure(padding=10)


class PestaniaCategorias(PestaniaBase):
    COLUMNAS = ("ID", "Nombre", "Descripción")

    def __init__(self, maestro):
        super().__init__(maestro)
        formulario = ttk.LabelFrame(self, text="  Datos de la categoría  ",
                                     style="Tarjeta.TLabelframe", padding=14)
        formulario.pack(fill="x", padx=4, pady=(0, 10))

        _etiqueta_campo(formulario, "ID (actualizar/eliminar)", 0)
        self.entrada_id = ttk.Entry(formulario, width=12)
        self.entrada_id.grid(row=0, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Nombre", 1)
        self.entrada_nombre = ttk.Entry(formulario, width=42)
        self.entrada_nombre.grid(row=1, column=1, columnspan=3, sticky="we", padx=6, pady=4)

        _etiqueta_campo(formulario, "Descripción", 2)
        self.entrada_descripcion = ttk.Entry(formulario, width=70)
        self.entrada_descripcion.grid(row=2, column=1, columnspan=3, sticky="we", padx=6, pady=4)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=4, pady=(0, 10))
        ttk.Button(botones, text="Crear", style="Exito.TButton",
                   command=self.crear).pack(side="left", padx=3)
        ttk.Button(botones, text="Actualizar", command=self.actualizar).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", style="Peligro.TButton",
                   command=self.eliminar).pack(side="left", padx=3)
        ttk.Button(botones, text="Refrescar", style="Secundario.TButton",
                   command=self.refrescar).pack(side="right", padx=3)

        marco, self.tabla = _crear_tabla(self, self.COLUMNAS, anchos=(60, 200, 480))
        marco.pack(fill="both", expand=True, padx=4)
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar)
        self.refrescar()

    def _al_seleccionar(self, _evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        valores = self.tabla.item(seleccion[0], "values")
        for entrada, indice in ((self.entrada_id, 0), (self.entrada_nombre, 1),
                                 (self.entrada_descripcion, 2)):
            entrada.delete(0, "end"); entrada.insert(0, valores[indice])

    def crear(self):
        ok, mensaje = crud.crear_categoria(self.entrada_nombre.get(), self.entrada_descripcion.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def actualizar(self):
        ok, mensaje = crud.actualizar_categoria(self.entrada_id.get(), self.entrada_nombre.get(),
                                                 self.entrada_descripcion.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def eliminar(self):
        ok, mensaje = crud.eliminar_categoria(self.entrada_id.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def refrescar(self):
        _llenar_tabla(self.tabla, crud.consultar_categoria())


class PestaniaEquipos(PestaniaBase):
    COLUMNAS = ("ID", "Nombre", "CatID", "Categoría", "Precio diario",
                "Stock total", "Stock disponible", "Tipo")

    def __init__(self, maestro):
        super().__init__(maestro)
        formulario = ttk.LabelFrame(self, text="  Datos del equipo  ",
                                     style="Tarjeta.TLabelframe", padding=14)
        formulario.pack(fill="x", padx=4, pady=(0, 10))

        _etiqueta_campo(formulario, "ID (actualizar/eliminar)", 0)
        self.entrada_id = ttk.Entry(formulario, width=12)
        self.entrada_id.grid(row=0, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Nombre", 1)
        self.entrada_nombre = ttk.Entry(formulario, width=32)
        self.entrada_nombre.grid(row=1, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "ID categoría", 1, columna=2)
        self.entrada_categoria = ttk.Entry(formulario, width=12)
        self.entrada_categoria.grid(row=1, column=3, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Precio diario", 2)
        self.entrada_precio = ttk.Entry(formulario, width=16)
        self.entrada_precio.grid(row=2, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Stock total", 2, columna=2)
        self.entrada_stock = ttk.Entry(formulario, width=12)
        self.entrada_stock.grid(row=2, column=3, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Tipo", 3)
        self.combo_tipo = ttk.Combobox(formulario, values=TIPOS, state="readonly", width=18)
        self.combo_tipo.set("otro")
        self.combo_tipo.grid(row=3, column=1, sticky="w", padx=6, pady=4)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=4, pady=(0, 10))
        ttk.Button(botones, text="Crear", style="Exito.TButton",
                   command=self.crear).pack(side="left", padx=3)
        ttk.Button(botones, text="Actualizar", command=self.actualizar).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", style="Peligro.TButton",
                   command=self.eliminar).pack(side="left", padx=3)
        ttk.Button(botones, text="Solo disponibles", style="Secundario.TButton",
                   command=self.mostrar_disponibles).pack(side="right", padx=3)
        ttk.Button(botones, text="Todos", style="Secundario.TButton",
                   command=self.refrescar).pack(side="right", padx=3)

        marco, self.tabla = _crear_tabla(self, self.COLUMNAS,
                                          anchos=(50, 190, 60, 150, 110, 90, 130, 100))
        marco.pack(fill="both", expand=True, padx=4)
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar)
        self.refrescar()

    def _al_seleccionar(self, _evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        valores = self.tabla.item(seleccion[0], "values")
        for entrada, indice in ((self.entrada_id, 0), (self.entrada_nombre, 1),
                                 (self.entrada_categoria, 2), (self.entrada_precio, 4),
                                 (self.entrada_stock, 5)):
            entrada.delete(0, "end"); entrada.insert(0, valores[indice])
        self.combo_tipo.set(valores[7])

    def crear(self):
        ok, mensaje = crud.crear_equipo(self.entrada_nombre.get(), self.entrada_categoria.get(),
                                         self.entrada_precio.get(), self.entrada_stock.get(),
                                         tipo=self.combo_tipo.get() or "otro")
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def actualizar(self):
        ok, mensaje = crud.actualizar_equipo(self.entrada_id.get(), self.entrada_nombre.get(),
                                              self.entrada_categoria.get(), self.entrada_precio.get(),
                                              self.entrada_stock.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def eliminar(self):
        ok, mensaje = crud.eliminar_equipo(self.entrada_id.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def refrescar(self):
        _llenar_tabla(self.tabla, crud.consultar_equipo())

    def mostrar_disponibles(self):
        _llenar_tabla(self.tabla, crud.consultar_equipos_disponibles())


class PestaniaClientes(PestaniaBase):
    COLUMNAS = ("ID", "Nombre", "Correo", "Teléfono")

    def __init__(self, maestro):
        super().__init__(maestro)
        formulario = ttk.LabelFrame(self, text="  Datos del cliente  ",
                                     style="Tarjeta.TLabelframe", padding=14)
        formulario.pack(fill="x", padx=4, pady=(0, 10))

        _etiqueta_campo(formulario, "ID (actualizar/eliminar)", 0)
        self.entrada_id = ttk.Entry(formulario, width=12)
        self.entrada_id.grid(row=0, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Nombre", 1)
        self.entrada_nombre = ttk.Entry(formulario, width=42)
        self.entrada_nombre.grid(row=1, column=1, sticky="we", padx=6, pady=4)

        _etiqueta_campo(formulario, "Correo", 2)
        self.entrada_correo = ttk.Entry(formulario, width=42)
        self.entrada_correo.grid(row=2, column=1, sticky="we", padx=6, pady=4)

        _etiqueta_campo(formulario, "Teléfono", 3)
        self.entrada_telefono = ttk.Entry(formulario, width=22)
        self.entrada_telefono.grid(row=3, column=1, sticky="w", padx=6, pady=4)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=4, pady=(0, 10))
        ttk.Button(botones, text="Crear", style="Exito.TButton",
                   command=self.crear).pack(side="left", padx=3)
        ttk.Button(botones, text="Actualizar", command=self.actualizar).pack(side="left", padx=3)
        ttk.Button(botones, text="Eliminar", style="Peligro.TButton",
                   command=self.eliminar).pack(side="left", padx=3)
        ttk.Button(botones, text="Refrescar", style="Secundario.TButton",
                   command=self.refrescar).pack(side="right", padx=3)

        marco, self.tabla = _crear_tabla(self, self.COLUMNAS, anchos=(60, 240, 280, 160))
        marco.pack(fill="both", expand=True, padx=4)
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar)
        self.refrescar()

    def _al_seleccionar(self, _evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        valores = self.tabla.item(seleccion[0], "values")
        for entrada, indice in ((self.entrada_id, 0), (self.entrada_nombre, 1),
                                 (self.entrada_correo, 2), (self.entrada_telefono, 3)):
            entrada.delete(0, "end"); entrada.insert(0, valores[indice])

    def crear(self):
        ok, mensaje = crud.crear_cliente(self.entrada_nombre.get(), self.entrada_correo.get(),
                                          self.entrada_telefono.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def actualizar(self):
        ok, mensaje = crud.actualizar_cliente(self.entrada_id.get(), self.entrada_nombre.get(),
                                               self.entrada_correo.get(), self.entrada_telefono.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def eliminar(self):
        ok, mensaje = crud.eliminar_cliente(self.entrada_id.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def refrescar(self):
        _llenar_tabla(self.tabla, crud.consultar_cliente())


class PestaniaArriendos(PestaniaBase):
    COLUMNAS = ("ID", "Equipo", "Cliente", "Inicio", "Fin prevista",
                "Cantidad", "Estado", "Precio total")

    def __init__(self, maestro):
        super().__init__(maestro)
        formulario = ttk.LabelFrame(self, text="  Registrar arriendo / devolución  ",
                                     style="Tarjeta.TLabelframe", padding=14)
        formulario.pack(fill="x", padx=4, pady=(0, 10))

        _etiqueta_campo(formulario, "ID equipo", 0, columna=0)
        self.entrada_equipo = ttk.Entry(formulario, width=12)
        self.entrada_equipo.grid(row=0, column=1, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "ID cliente", 0, columna=2)
        self.entrada_cliente = ttk.Entry(formulario, width=12)
        self.entrada_cliente.grid(row=0, column=3, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "Cantidad", 0, columna=4)
        self.entrada_cantidad = ttk.Entry(formulario, width=10)
        self.entrada_cantidad.grid(row=0, column=5, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, f"Inicio ({FORMATO_FECHA})", 1)
        self.entrada_inicio = ttk.Entry(formulario, width=22)
        self.entrada_inicio.insert(0, datetime.now().strftime(FORMATO_FECHA))
        self.entrada_inicio.grid(row=1, column=1, columnspan=2, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, f"Fin prevista ({FORMATO_FECHA})", 1, columna=3)
        self.entrada_fin = ttk.Entry(formulario, width=22)
        self.entrada_fin.grid(row=1, column=4, columnspan=2, sticky="w", padx=6, pady=4)

        _etiqueta_campo(formulario, "ID arriendo (devolver)", 2)
        self.entrada_arriendo = ttk.Entry(formulario, width=12)
        self.entrada_arriendo.grid(row=2, column=1, sticky="w", padx=6, pady=4)

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=4, pady=(0, 10))
        ttk.Button(botones, text="Registrar arriendo", style="Exito.TButton",
                   command=self.crear).pack(side="left", padx=3)
        ttk.Button(botones, text="Registrar devolución",
                   command=self.devolver).pack(side="left", padx=3)
        ttk.Button(botones, text="Solo activos", style="Secundario.TButton",
                   command=self.mostrar_activos).pack(side="right", padx=3)
        ttk.Button(botones, text="Historial completo", style="Secundario.TButton",
                   command=self.refrescar).pack(side="right", padx=3)

        marco, self.tabla = _crear_tabla(self, self.COLUMNAS,
                                          anchos=(50, 180, 180, 140, 140, 80, 100, 110))
        marco.pack(fill="both", expand=True, padx=4)
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar)
        self.refrescar()

    def _al_seleccionar(self, _evento):
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        valores = self.tabla.item(seleccion[0], "values")
        self.entrada_arriendo.delete(0, "end")
        self.entrada_arriendo.insert(0, valores[0])

    def crear(self):
        ok, mensaje = crud.crear_arriendo(self.entrada_equipo.get(), self.entrada_cliente.get(),
                                           self.entrada_inicio.get(), self.entrada_fin.get(),
                                           self.entrada_cantidad.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def devolver(self):
        ok, mensaje = crud.devolver_arriendo(self.entrada_arriendo.get())
        _mostrar_resultado(ok, mensaje)
        if ok: self.refrescar()

    def refrescar(self):
        _llenar_tabla(self.tabla, crud.consultar_arriendo())

    def mostrar_activos(self):
        _llenar_tabla(self.tabla, crud.consultar_arriendos_activos())


class PestaniaReportes(PestaniaBase):
    def __init__(self, maestro):
        super().__init__(maestro)
        tarjeta = ttk.LabelFrame(self, text="  Reportes y utilidades  ",
                                  style="Tarjeta.TLabelframe", padding=20)
        tarjeta.pack(fill="both", expand=True, padx=4, pady=4)

        ttk.Label(tarjeta,
                  text="Gráficos Matplotlib generados desde la base de datos real",
                  style="Seccion.TLabel").pack(anchor="w", pady=(0, 4))
        ttk.Label(tarjeta,
                  text="• Cantidad de arriendos por categoría\n• Equipos con mayor número de arriendos",
                  style="Suave.TLabel", justify="left").pack(anchor="w", pady=(0, 10))

        ttk.Button(tarjeta, text="Mostrar gráficos", style="Exito.TButton",
                   command=self._mostrar).pack(anchor="w", pady=(0, 20))

        ttk.Label(tarjeta, text="Datos de ejemplo", style="Seccion.TLabel").pack(anchor="w")
        ttk.Label(tarjeta,
                  text="Carga categorías, equipos, clientes y arriendos de prueba para demostrar la aplicación.",
                  style="Suave.TLabel", wraplength=700, justify="left").pack(anchor="w", pady=(0, 10))

        ttk.Button(tarjeta, text="Cargar datos de ejemplo",
                   command=self._sembrar).pack(anchor="w")

    def _mostrar(self):
        try:
            graficos.mostrar_graficos()
        except Exception as error:
            messagebox.showerror("Error", f"No se pudieron generar los gráficos:\n{error}")

    def _sembrar(self):
        if not messagebox.askyesno("Cargar datos",
                                    "Esto solo tiene efecto si la base de datos está vacía. ¿Continuar?"):
            return
        ok, mensaje = seeder.sembrar()
        _mostrar_resultado(ok, mensaje)
