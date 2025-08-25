import os
import time
import threading
import tkinter as tk
from tkinter import messagebox

class ShutdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Apagado automático")
        self.root.geometry("350x200")
        self.root.config(bg="#1e1e1e")

        # Entrada de minutos
        self.label = tk.Label(root, text="Ponme el Tiempo L0K0:", font=("Arial", 12), fg="white", bg="#1e1e1e")
        self.label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 14), justify="center")
        self.entry.pack(pady=5)

        # Botón iniciar
        self.start_button = tk.Button(root, text="Iniciar temporizador", command=self.start_timer, bg="#3cba54", fg="white", font=("Arial", 12, "bold"))
        self.start_button.pack(pady=10)

        # Contador
        self.timer_label = tk.Label(root, text="", font=("Consolas", 24, "bold"), fg="red", bg="#1e1e1e")
        self.timer_label.pack(pady=10)

        self.running = False

    def countdown(self, seconds):
        while seconds > 0 and self.running:
            mins, secs = divmod(seconds, 60)
            time_str = f"{mins:02d}:{secs:02d}"

            # Animación: alternar color entre rojo y amarillo
            current_color = self.timer_label.cget("fg")
            new_color = "yellow" if current_color == "red" else "red"
            self.timer_label.config(text=time_str, fg=new_color)

            time.sleep(1)
            seconds -= 1

        if self.running:
            self.timer_label.config(text="00:00", fg="white")
            # Apagado directo sin preguntar
            os.system("shutdown /s /t 1")

    def start_timer(self):
        try:
            minutes = int(self.entry.get())
            if minutes <= 0:
                raise ValueError

            total_seconds = minutes * 60
            self.running = True

            # Hilo para no congelar la ventana
            t = threading.Thread(target=self.countdown, args=(total_seconds,))
            t.daemon = True
            t.start()

        except ValueError:
            messagebox.showerror("Error", "Introduce un número válido de minutos.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ShutdownTimer(root)
    root.mainloop()
