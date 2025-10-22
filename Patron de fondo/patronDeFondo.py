#Jaider Andres Oquendo Zapata - Camila Montoya Zapata

#Programa para validar dos imágenes extrayendo la diferencia de pixeles.
#adjuntamos dos imagenes generadas con Gemeni para el ejemplo.

#Esto se puede entender como:
#ImagenB = ImagenAB − ImagenA
#donde:
#ImagenA → el fondo o patrón base.
#ImagenAB → la imagen que contiene el fondo más un objeto.
#ImagenB → el resultado: solo el objeto detectado (lo nuevo o diferente).

#El programa permitirá: Seleccionar dos imágenes (fondo y mezcla); calcular la diferencia visual entre ambas.
#Mostrar una ventana con el resultado (ImagenB) resaltando las diferencias y opcionalmente guarda la imagen resultante.

import cv2
import os
from tkinter import Tk, filedialog, messagebox

def suprimir_fondo(ruta_fondo, ruta_objeto):
    try:
        fondo = cv2.imread(ruta_fondo)
        objeto = cv2.imread(ruta_objeto)

        if fondo is None or objeto is None:
            messagebox.showerror("Error", "No se pudieron cargar las imágenes.")
            return

        if fondo.shape != objeto.shape:
            objeto = cv2.resize(objeto, (fondo.shape[1], fondo.shape[0]))

        diferencia = cv2.absdiff(objeto, fondo)
        gris = cv2.cvtColor(diferencia, cv2.COLOR_BGR2GRAY)
        _, mascara = cv2.threshold(gris, 30, 255, cv2.THRESH_BINARY)
        resultado = cv2.bitwise_and(objeto, objeto, mask=mascara)

        # Crea ventanas redimensionables
        cv2.namedWindow("Imagen Fondo (A)", cv2.WINDOW_NORMAL)
        cv2.namedWindow("Imagen Original (AB)", cv2.WINDOW_NORMAL)
        cv2.namedWindow("Diferencia (B)", cv2.WINDOW_NORMAL)

        # Redimensiona las ventanas (ancho, alto)
        cv2.resizeWindow("Imagen Fondo (A)", 400, 300)
        cv2.resizeWindow("Imagen Original (AB)", 400, 300)
        cv2.resizeWindow("Diferencia (B)", 400, 300)

        # Posiciona las ventanas (x, y)
        cv2.moveWindow("Imagen Fondo (A)", 100, 100)
        cv2.moveWindow("Imagen Original (AB)", 550, 100)
        cv2.moveWindow("Diferencia (B)", 1000, 100)

        # Muestra las imágenes
        cv2.imshow("Imagen Fondo (A)", fondo)
        cv2.imshow("Imagen Original (AB)", objeto)
        cv2.imshow("Diferencia (B)", resultado)

        # Guarda resultado
        carpeta_salida = os.path.dirname(ruta_objeto)
        ruta_resultado = os.path.join(carpeta_salida, "resultado.png")
        cv2.imwrite(ruta_resultado, resultado)

        messagebox.showinfo("Resultado Guardado",
                            f"La diferencia se ha guardado correctamente como:\n{ruta_resultado}")

        cv2.waitKey(0)
        cv2.destroyAllWindows()

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema al procesar las imágenes:\n{e}")


def seleccionar_y_procesar():
    messagebox.showinfo("Supresión de Fondo", "Seleccione la imagen base (solo fondo).")
    ruta_fondo = filedialog.askopenfilename(
        title="Seleccionar imagen base",
        filetypes=[("Imágenes", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")]
    )

    if not ruta_fondo:
        messagebox.showwarning("Atención", "No seleccionó la imagen base.")
        return

    messagebox.showinfo("Supresión de Fondo", "Seleccione la imagen con el objeto (fondo + objeto).")
    ruta_objeto = filedialog.askopenfilename(
        title="Seleccionar imagen con objeto",
        filetypes=[("Imágenes", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")]
    )

    if not ruta_objeto:
        messagebox.showwarning("Atención", "No seleccionó la segunda imagen.")
        return

    suprimir_fondo(ruta_fondo, ruta_objeto)


if __name__ == "__main__":
    ventana = Tk()
    ventana.withdraw()
    seleccionar_y_procesar()

