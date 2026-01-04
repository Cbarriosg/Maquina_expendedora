import tkinter as tk
from PIL import Image, ImageTk

class Interfaz_1:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Estructuras Discretas II")
        self.window.geometry("800x600+200+50")
        
        self.canvas_fondo = tk.Canvas(self.window, highlightthickness=0)
        self.canvas_fondo.pack(fill="both", expand=True)

        self.imagenes = {}
        self.timer_redibujo = None

        self.boton_servir = tk.Button(
            self.window, 
            text="SERVIR JUGO", 
            command=self.servir_jugo,
            bg="lightblue", fg="black",
            font=("Arial", 10, "bold"),
            relief="raised", padx=10
        )

        self.window.bind("<Configure>", self.redimension_boton)

        self.window.mainloop()

    def ajustar_imagen(self, ruta, ancho, alto):
        clave = f"{ruta}_{ancho}_{alto}"
        if clave not in self.imagenes:
            img = Image.open(ruta)
            img = img.resize((ancho, alto), Image.Resampling.LANCZOS)
            self.imagenes[clave] = ImageTk.PhotoImage(img)
        return self.imagenes[clave]
    
    def redimension_boton(self, event=None):
        if self.timer_redibujo:
            self.window.after_cancel(self.timer_redibujo)
        self.timer_redibujo = self.window.after(15, self.redibujar_fondo)

    def redibujar_fondo(self, event=None):
        self.canvas_fondo.delete("all")
        
        #Dimensiones de la ventana
        w = self.window.winfo_width()
        h = self.window.winfo_height()

        #Fondo
        self.canvas_fondo.create_rectangle(0, 0, w, h*0.75, fill="#87CEEB", outline="")
        self.canvas_fondo.create_rectangle(0, h*0.75, w, h, fill="#228B22", outline="")

        #Dimensiones de la dispensadora
        ancho_m = w * 0.5
        alto_m = h * 0.45
        x1 = (w / 2.5) - (ancho_m / 2)
        y1 = (h / 2) - (alto_m / 4)
        x2 = x1 + ancho_m
        y2 = y1 + alto_m

        #Cuerpo de la dispensadora
        self.canvas_fondo.create_rectangle(x1, y1, x2, y2, fill="#d1d1d1", outline="#777", width=2)

        #Tanques de jugo
        ancho_tanque = ancho_m / 3.1
        nombres_jugos =["Limón", "Manzana", "Naranja"]
        colores_jugos = ["#7BFF00", "#fffb14", "#f77700"]

        for x in range(3):
            tx1 = x1 + (x * (ancho_tanque + 5))
            ty1 = y1 - (alto_m * 0.6)

            #Tapa blanca
            self.canvas_fondo.create_rectangle(tx1, ty1, tx1+ancho_tanque, ty1+20, fill="white", outline="#ccc")

            #Contenedores con jugo
            self.canvas_fondo.create_rectangle(tx1, ty1+20, tx1+ancho_tanque, y1, fill="#e1e1e1", outline="#aaa")
            self.canvas_fondo.create_rectangle(tx1+4, ty1+50, tx1+ancho_tanque-4, y1-2, fill=colores_jugos[x], outline="")
            self.canvas_fondo.create_text(tx1 + (ancho_tanque/2), ty1 + 10, text=nombres_jugos[x], font=("Arial", 10, "bold"))

        #Pantalla de información
        self.canvas_fondo.create_rectangle(x1+20, y1+40, x1+(ancho_m*0.6), y1+140, fill="black", outline="#333", width=3)  
        self.canvas_fondo.create_text(x1+(ancho_m*0.3), y1+80, text="SALDO: $0\nELIJA BEBIDA", fill="#39FF14", font=("Courier", 12, "bold"), justify="center")

        #Botones de jugos
        botones_jugo = y1 + 40
        separacion_botones = 50
        centro_x_botones_jugos = x1 + (ancho_m * 0.80)

        configurar_botones = {
            "limon": ("limon.png", centro_x_botones_jugos - separacion_botones, botones_jugo, 60,60),
            "manzana": ("manzana.png", centro_x_botones_jugos, botones_jugo, 70,70),
            "naranja": ("naranja.png", centro_x_botones_jugos + separacion_botones, botones_jugo, 50,50)
        }

        for nombre, (ruta, bx, by, bw, bh) in configurar_botones.items():
            try:
                self.imagenes[nombre] = self.ajustar_imagen(ruta, bw, bh)
                boton_jugo =self.canvas_fondo.create_image(bx, by, image=self.imagenes[nombre], tags=f"btn_{nombre}")
                self.canvas_fondo.tag_bind(f"btn_{nombre}", "<Button-1>", lambda e, sabor=nombre: self.seleccionar_jugo(sabor))
            except Exception as e:
                print(f"No se pudo cargar {ruta}: {e}")

        #Botones de monedas
        botones_monedas = y1 + 80
        separacion_botones_monedas = 50
        centro_x_botones_monedas = x1 + ancho_m * 0.80
        configurar_monedas = {
            "cinco": ("boton_5.png", centro_x_botones_monedas - separacion_botones_monedas, botones_monedas, 60,60),
            "diez": ("boton_10.png", centro_x_botones_monedas, botones_monedas, 60,60),
            "veinticinco": ("boton_25.png", centro_x_botones_monedas + separacion_botones_monedas, botones_monedas, 45,45)
        }
        for nombre, (ruta, bx, by, bw, bh) in configurar_monedas.items():
            try:
                self.imagenes[nombre] = self.ajustar_imagen(ruta, bw, bh)
                boton_moneda = self.canvas_fondo.create_image(bx, by, image=self.imagenes[nombre], tags=f"btn_{nombre}")
                self.canvas_fondo.tag_bind(f"btn_{nombre}", "<Button-1>", lambda e, valor=nombre: self.insertar_moneda(valor))
            except Exception as e:
                print(f"No se pudo cargar {ruta}: {e}")
        
        #Boton para servir jugo
        self.canvas_fondo.create_window(centro_x_botones_jugos, y1 + 125, window=self.boton_servir, anchor="center" ) 
        self.boton_servir.lift()

        #Salida del jugo
        centro_pantalla = w / 2     

        ancho_receptaculo_jugo = ancho_m * 0.2
        ancho_tubo = 15

        rx1 = centro_pantalla * 0.5
        rx2 = centro_pantalla + (ancho_receptaculo_jugo * 0.5)
        centro_del_cuadro = (rx1 + rx2) / 2
        
        self.canvas_fondo.create_rectangle(rx1, y2 - 120 , rx2, y2 - 10, fill="#555", outline="#333", width=2)
        self.canvas_fondo.create_rectangle(rx1 + 5, y2 - 115, rx2 - 5, y2 - 15, fill="#222", outline="")

        for x in range(-1, 2):
            pos_tubo_x = centro_del_cuadro + (x * 80)
            tx1 = pos_tubo_x - (ancho_tubo / 2)
            tx2 = pos_tubo_x + (ancho_tubo / 2)
            self.canvas_fondo.create_rectangle(tx1, y2 - 115, tx2, y2 - 80, fill="#aaa", outline="#777", width=2)

    def servir_jugo(self):
        print("Sirviendo jugo...")

    def seleccionar_jugo(self, sabor):
        print(f"Seleccionado: {sabor}")

    def insertar_moneda(self, valor):
        print(f"Moneda insertada: {valor}")


if __name__=="__main__":
    Interfaz_1()