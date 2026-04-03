import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Agenda Digital Profesional - Luis Flores")
        self.root.geometry("650x750")
        self.servicio = TareaServicio()

        # El constructor solo orquesta la llamada a métodos
        self._configurar_interfaz()
        self._configurar_eventos()
        self.refrescar_lista()

    def _configurar_interfaz(self):
        """Método para organizar la creación de widgets (Limpieza del constructor)."""
        # --- MATERIA ---
        tk.Label(self.root, text="Ingrese Materia:", font=("Arial", 10, "bold")).pack(pady=(10, 0))
        self.entrada_materia = tk.Entry(self.root, width=50, font=("Arial", 11))
        self.entrada_materia.pack(pady=5)
        self.entrada_materia.focus()

        # --- TÍTULO TAREA ---
        tk.Label(self.root, text="Título Tarea (Descripción):", font=("Arial", 10, "bold")).pack(pady=(5, 0))
        self.entrada_desc = tk.Entry(self.root, width=50, font=("Arial", 11))
        self.entrada_desc.pack(pady=5)

        # --- PRIORIDAD ---
        tk.Label(self.root, text="Prioridad (Alta / Media / Baja):", font=("Arial", 10, "bold")).pack(pady=(5, 0))
        self.entrada_prio = tk.Entry(self.root, width=50, font=("Arial", 11))
        self.entrada_prio.insert(0, "Media")
        self.entrada_prio.pack(pady=5)

        # --- FECHA ---
        tk.Label(self.root, text="Fecha de entrega (AAAA-MM-DD):", font=("Arial", 10, "bold")).pack(pady=(5, 0))
        self.entrada_fecha = tk.Entry(self.root, width=50, font=("Arial", 11))
        self.entrada_fecha.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.entrada_fecha.pack(pady=5)

        # Botón Principal (Referencia directa al método, sin lambda)
        tk.Button(self.root, text="Añadir a la Agenda", font=("Arial", 10, "bold"),
                  bg="#2196F3", fg="white", width=30, command=self.manejador_agregar).pack(pady=15)

        # Listbox
        self.lista_box = tk.Listbox(self.root, width=85, height=18, font=("Consolas", 9))
        self.lista_box.pack(pady=10, padx=20)

        # Botones de gestión
        tk.Button(self.root, text="Marcar como Finalizada", bg="#C8E6C9", width=30,
                  command=self.manejador_completar).pack(pady=2)
        tk.Button(self.root, text="Eliminar de la Agenda", bg="#FFCDD2", width=30,
                  command=self.manejador_eliminar).pack(pady=5)

    def _configurar_eventos(self):
        """Método para centralizar todos los atajos de teclado (Events Binding)."""
        # Los métodos vinculados con bind DEBEN recibir un argumento 'event'.
        self.root.bind("<Return>", self.manejador_agregar)  # Enter para agregar
        self.root.bind("<c>", self.manejador_completar)  # 'c' para completar
        self.root.bind("<C>", self.manejador_completar)  # 'C' Mayúscula
        self.root.bind("<Delete>", self.manejador_eliminar)  # Suprimir para eliminar
        self.root.bind("<Escape>", self._salir_aplicacion)  # Escape para cerrar

    def _salir_aplicacion(self, event=None):
        """Método de salida limpia."""
        self.root.destroy()

    def validar_fecha(self, fecha_str):
        try:
            datetime.strptime(fecha_str, '%Y-%m-%d')
            return True
        except ValueError:
            return False

    def manejador_agregar(self, event=None):
        """Agrega una tarea. 'event=None' permite que funcione con botón y con teclado."""
        materia = self.entrada_materia.get().strip()
        desc = self.entrada_desc.get().strip()
        prio_raw = self.entrada_prio.get().strip().lower()
        fecha = self.entrada_fecha.get().strip()

        if not materia or not desc or not fecha:
            messagebox.showwarning("Atención", "Todos los campos son obligatorios.")
            return

        if prio_raw not in ["alta", "media", "baja"]:
            messagebox.showerror("Error", "Escriba solo: Alta, Media o Baja.")
            return

        if not self.validar_fecha(fecha):
            messagebox.showerror("Error", "Formato: AAAA-MM-DD")
            return

        self.servicio.añadir_tarea(materia, desc, prio_raw.capitalize(), fecha)

        # Limpieza
        self.entrada_materia.delete(0, tk.END)
        self.entrada_desc.delete(0, tk.END)
        self.entrada_materia.focus()
        self.refrescar_lista()

    def manejador_completar(self, event=None):
        seleccion = self.lista_box.curselection()
        if seleccion:
            self.servicio.marcar_completada(seleccion[0])
            self.refrescar_lista()

    def manejador_eliminar(self, event=None):
        seleccion = self.lista_box.curselection()
        if seleccion:
            # Buena práctica: pedir confirmación antes de borrar
            if messagebox.askyesno("Confirmar", "¿Seguro que desea eliminar esta tarea?"):
                self.servicio.eliminar_tarea(seleccion[0])
                self.refrescar_lista()

    def refrescar_lista(self):
        self.lista_box.delete(0, tk.END)
        for i, tarea in enumerate(self.servicio.obtener_todas()):
            if tarea.completada:
                prefijo = "✔ [HECHO]"
                texto = f"{prefijo} {tarea.titulo}: {tarea.descripcion} - Finalizada"
            else:
                prefijo = f"✖ [{tarea.prioridad.upper()}]"
                texto = f"{prefijo} {tarea.titulo}: {tarea.descripcion} - Vence: {tarea.fecha}"

            self.lista_box.insert(tk.END, texto)

            # Colores
            if tarea.completada:
                bg, fg = "#E8F5E9", "#2E7D32"
            else:
                prio = tarea.prioridad.lower().strip()
                colores = {
                    "alta": ("#FFEBEE", "#B71C1C"),
                    "media": ("#FFFDE7", "#FBC02D"),
                    "baja": ("#E3F2FD", "#1976D2")
                }
                bg, fg = colores.get(prio, ("white", "black"))

            self.lista_box.itemconfig(i, bg=bg, fg=fg)