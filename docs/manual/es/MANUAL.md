# MoveSpotter — Manual de usuario

MoveSpotter busca en un vídeo, en el escritorio o en el flujo de una cámara los **objetos en movimiento que coinciden con los filtros** que elijas: tipo de objeto, color, dirección, velocidad y zona de la imagen. De cada objeto encontrado guarda un fragmento breve de vídeo, con unos segundos antes y después, y al final escribe un informe de texto.

Este manual describe la versión compilada, `MoveSpotter.exe`. Los números naranjas de las imágenes corresponden a las listas numeradas del texto.

## Índice

- [1. Antes de empezar](#1-antes-de-empezar)
- [2. La ventana principal](#2-la-ventana-principal)
- [3. Elegir la fuente](#3-elegir-la-fuente)
- [4. Trazar el área del escritorio](#4-trazar-el-área-del-escritorio)
- [5. Parámetros comunes](#5-parámetros-comunes)
- [6. Filtros](#6-filtros)
- [7. Iniciar el análisis](#7-iniciar-el-análisis)
- [8. Los resultados](#8-los-resultados)
- [9. Idioma y manual](#9-idioma-y-manual)
- [10. Atajos de teclado](#10-atajos-de-teclado)
- [11. Problemas frecuentes](#11-problemas-frecuentes)
- [12. Licencias y créditos](#12-licencias-y-créditos)

---

## 1. Antes de empezar

Necesitas un PC con Windows 10 u 11 de 64 bits. MoveSpotter no se instala: es un solo archivo, `MoveSpotter.exe`, que se guarda en una carpeta junto con la carpeta `models`.

```
MoveSpotter\
    MoveSpotter.exe
    models\
        yolov8m_320.onnx
        yolov8m_480.onnx
        yolov8m_640.onnx
```

- **La carpeta `models` debe estar junto al exe.** Contiene los tres modelos que reconocen los objetos. Si falta, al iniciar el análisis aparece el error **Falta el modelo**.
- **Tarjeta gráfica.** El programa usa la tarjeta gráfica de cualquier marca (NVIDIA, AMD, Intel, también integrada) a través de DirectX 12. Si no hay una tarjeta adecuada usa el procesador: funciona igual, pero más despacio.
- **Ajustes.** Lo que elijas en la ventana se guarda en el archivo `config.json` junto al exe y se recupera la próxima vez que abras el programa.
- **Ningún dato sale del PC.** Todo el análisis se hace en tu ordenador.

**En el primer inicio** el programa pide dos cosas antes de abrirse.

![Elección del idioma](00-language.png)

1. **El idioma.** Pulsa el que prefieras: podrás cambiarlo después desde la ventana principal.

![Términos de uso](00-terms.png)

2. **Los términos de uso**, en el idioma elegido: describen el uso permitido y explican que el programa se proporciona «tal cual», sin garantías y sin responsabilidad del autor. Desplaza el texto hasta el final.
3. **Rechazo** cierra el programa.
4. **Acepto** se activa solo después de desplazar el texto hasta el final: púlsalo para abrir el programa.

La elección se recuerda: las veces siguientes el programa se abre directamente. Los términos solo se vuelven a mostrar si cambian con una versión nueva. El texto completo está también en el archivo `TERMS.md`.

## 2. La ventana principal

![La ventana principal](01-main.png)

1. **Pestañas de las fuentes.** Elige de dónde llega el vídeo: Archivo de vídeo, Escritorio (en vivo), Escritorio (área) o Flujo RTSP.
2. **Ajustes de la fuente.** Cambian según la pestaña elegida. Consulta [Elegir la fuente](#3-elegir-la-fuente).
3. **Parámetros comunes.** Carpeta de salida, duración de los fragmentos, modelo y precisión: valen para todas las fuentes. Consulta [Parámetros comunes](#5-parámetros-comunes).
4. **Filtros.** Describen el objeto que buscas. Consulta [Filtros](#6-filtros).
5. **Iniciar** y **Detener** inician y detienen el análisis.
6. **Vídeo.** Durante el análisis aquí se reproduce el vídeo, con una mira roja sobre los objetos encontrados.
7. **Fila de estado.** Progreso, contadores y los botones para abrir los resultados.
8. **Manual** abre este manual. El menú de al lado cambia el **idioma** del programa.

Debajo, en el pie de la ventana, aparecen el último mensaje, el modelo en uso y los atajos de teclado.

## 3. Elegir la fuente

![Las cuatro fuentes](02-sources.png)

1. **Archivo de vídeo.** Escribe la ruta del vídeo o elígelo con el botón a la derecha del campo. Se aceptan los formatos más comunes: MP4, AVI, MOV, MKV, WEBM. El vídeo se analiza de principio a fin, más rápido que su duración real si el ordenador puede.
2. **Escritorio (en vivo).** El programa observa en directo un monitor entero. En **Monitor** eliges cuál: `0` significa todos los monitores juntos. **Fotogramas por segundo** indica cuántas imágenes por segundo capturar: 15 van bien casi siempre.
3. **Escritorio (área).** Como la anterior, pero observa solo un rectángulo de la pantalla, por ejemplo la ventana de un reproductor de vídeo o de un programa de videovigilancia. El rectángulo se traza con **Configurar**: consulta [Trazar el área del escritorio](#4-trazar-el-área-del-escritorio).
4. **Flujo RTSP.** El programa se conecta a una cámara IP o a un grabador de vídeo en red. Rellena:
   - **Usuario** y **Contraseña**: las credenciales de la cámara. Déjalos vacíos si no hacen falta.
   - **Host**: la dirección de la cámara, por ejemplo `192.168.1.64`.
   - **Puerto**: normalmente `554`.
   - **Ruta del flujo**: la ruta del flujo, que depende de la marca. La encuentras en el manual de la cámara. Ejemplo: `Streaming/Channels/101`.

Si ya tienes la dirección completa, del tipo `rtsp://192.168.1.64:554/Streaming/Channels/101`, puedes pegarla tal cual en el campo **Host**: el puerto y la ruta del flujo se toman de ahí.

La contraseña se guarda cifrada con la protección de datos de Windows: solo puede leerla tu usuario en este PC. Nunca aparece en el registro ni en el informe.

Si la conexión se cae, el programa lo intenta de nuevo por sí solo hasta cinco veces. Si no lo consigue, cierra el análisis y escribe igualmente el informe.

## 4. Trazar el área del escritorio

En la pestaña **Escritorio (área)** pulsa **Configurar**. La ventana de MoveSpotter se oculta y un velo oscuro cubre toda la pantalla.

![Trazar el área](03-area.png)

1. **El texto de arriba** recuerda qué hacer. Desaparece en cuanto empiezas a arrastrar.
2. **El rectángulo.** Mantén pulsado el botón izquierdo del ratón en una esquina del área y arrastra hasta la esquina opuesta.
3. **El tamaño** en píxeles del área que estás trazando.
4. **Las líneas guía** siguen al puntero y ayudan a alinearse. Cuando sueltas el botón, el área queda elegida y la ventana de MoveSpotter vuelve.

Para cancelar pulsa **Esc** o el botón derecho del ratón. Un rectángulo demasiado pequeño se ignora: basta con trazarlo de nuevo.

El área elegida aparece en el campo **Área a capturar** y queda guardada. Para cambiarla pulsa otra vez **Configurar**: el área anterior queda dibujada como referencia.

## 5. Parámetros comunes

Están debajo de las pestañas y valen para cualquier fuente.

| Campo | Para qué sirve |
| --- | --- |
| **Carpeta de salida** | Dónde se guardan los fragmentos y el informe. |
| **Seg. antes** | Cuántos segundos de vídeo conservar antes del momento en que se encuentra el objeto. |
| **Seg. después** | Cuántos segundos conservar después de que el objeto deja de verse. |
| **Modelo** | El modelo que reconoce los objetos. **640 (más preciso)** ve mejor los objetos pequeños y lejanos; **320 (más rápido)** es el más rápido; **480 (equilibrado)** queda en medio. |
| **Ejecución** | **Auto** usa la tarjeta gráfica si la hay, si no el procesador. Con **CPU** o **GPU (DirectML)** eliges tú. |
| **Preset** | Ajusta a la vez los dos campos siguientes. **Rápido**: un fotograma de cada tres, umbral alto. **Equilibrado**: todos los fotogramas, umbral medio. **Preciso**: umbral bajo, encuentra más pero puede equivocarse más. **Personalizado**: desbloquea los dos controles deslizantes. |
| **Fotogramas analizados** | Cuántos fotogramas mirar: todos, o uno de cada dos, tres, cuatro o cinco. Saltarse algunos hace el análisis más rápido. |
| **Confianza mínima** | Lo seguro que debe estar el programa antes de tener en cuenta un objeto. Un valor bajo encuentra más, uno alto se equivoca menos. |

## 6. Filtros

Los filtros describen el objeto que te interesa. Un objeto se señala solo si cumple **todos** los filtros ajustados. Un filtro que se deja en **cualquiera** no se aplica.

| Filtro | Opciones |
| --- | --- |
| **Objeto** | persona, coche, moto, bicicleta, camión / furgoneta, autobús, perro, gato. |
| **Color** | blanco, negro, rojo, azul, verde, amarillo, naranja, gris, plata. |
| **Dirección** | izquierda → derecha, derecha → izquierda, arriba → abajo, abajo → arriba. |
| **Velocidad** | despacio, a velocidad moderada, rápido. |
| **Zona** | izquierda, centro, derecha: el tercio de la imagen en el que está el objeto. |

El botón con la **×** a la derecha de los filtros los devuelve todos a **cualquiera**.

Algunas cosas que conviene saber:

- El **color** es el predominante del objeto, medido en varios fotogramas. Con poca luz, reflejos o a contraluz puede ser impreciso: si un objeto no se encuentra, prueba a quitar el filtro de color.
- La **velocidad** se estima por cuánto se desplaza el objeto en la imagen, no en kilómetros por hora: depende, por tanto, de la distancia y del encuadre.
- Un objeto se evalúa solo cuando ha **entrado por completo en la imagen**. Mientras aún está entrando por el borde el programa espera, porque una furgoneta vista a medias puede parecer un coche.

## 7. Iniciar el análisis

Pulsa **Iniciar** o la tecla **F5**. Tras unos segundos, el tiempo de cargar el modelo, el vídeo empieza a reproducirse.

![Análisis en curso](04-analysis.png)

1. **La mira roja** marca cada objeto que cumple los filtros y lo sigue mientras se mueve.
2. **El aviso** aparece un instante con cada nuevo objeto encontrado, junto con una señal acústica.
3. **La hora** en el vídeo: la posición en el archivo, o el tiempo transcurrido desde el inicio si la fuente es en directo.
4. **El progreso.** Con las fuentes en directo la barra se mueve de forma continua y al lado aparece `LIVE`.
5. **Los contadores**: posición, fotogramas analizados, velocidad de análisis, objetos encontrados y fragmentos guardados.
6. **Detener** (o la tecla **Esc**) detiene el análisis. Los fragmentos ya guardados se conservan y el informe se escribe igualmente.

Con un archivo el análisis termina solo al final del vídeo. Con el escritorio y con el flujo continúa hasta que pulses **Detener**.

Durante el análisis no se pueden cambiar la fuente ni el idioma. Si cierras la ventana mientras el análisis está en curso, el programa lo detiene, escribe el informe y después se cierra.

## 8. Los resultados

![Los resultados](05-results.png)

1. **Coincidencias**: la lista de los objetos encontrados, con hora, tipo, color, velocidad y zona.
2. **Registro**: lo que ha hecho el programa, con los posibles errores.
3. **Carpeta** abre la carpeta con los fragmentos.
4. **Informe** abre el informe de texto.
5. **Detalles** (o la tecla **F6**) muestra y oculta el panel con la lista y el registro. Si el análisis falla se abre solo.

En la carpeta de salida encuentras:

| Archivo | Contenido |
| --- | --- |
| `nombre_match_001.mp4`, `nombre_match_002.mp4`… | Un fragmento por cada paso, con la mira dibujada sobre los objetos. Si dos objetos pasan con poca diferencia de tiempo acaban en el mismo fragmento. |
| `nombre_match_report.txt` | El informe: fuente, modelo, filtros usados y la lista de los objetos encontrados con la hora. |

`nombre` es el nombre del vídeo analizado. Para las fuentes en directo es `desktop_`, `area_` o `rtsp_` seguido de la fecha y la hora de inicio, de modo que cada análisis tiene sus propios archivos.

## 9. Idioma y manual

El menú de arriba a la derecha, junto a **Manual**, cambia el idioma: italiano, English, Deutsch, Français, Español, Nederlands, Polski, Ελληνικά y Shqip. El idioma se elige en el primer inicio y puede cambiarse aquí en cualquier momento. El informe y el registro se escriben en el idioma elegido.

**Manual** (o la tecla **F1**) abre este manual en el idioma del programa. En la ventana del manual, el índice de la izquierda lleva a los capítulos, **Ctrl+F** busca en el texto y un clic en una imagen la abre a tamaño completo.

## 10. Atajos de teclado

| Tecla | Acción |
| --- | --- |
| **F1** | Abre el manual. |
| **F5** | Inicia el análisis. |
| **Esc** | Detiene el análisis. |
| **F6** | Muestra u oculta Detalles. |

## 11. Problemas frecuentes

**Aparece «Falta el modelo».** La carpeta `models` no está junto a `MoveSpotter.exe` o falta uno de los tres archivos. Vuelve a ponerla en su sitio.

**El análisis es lento.** Elige un modelo más pequeño, el preset **Rápido**, o aumenta el paso en **Fotogramas analizados**. Después de iniciar, comprueba en el pie de la ventana si la ejecución es `Dml` (tarjeta gráfica) o `CPU` (procesador).

**No se encuentra un objeto.** Quita un filtro cada vez, empezando por el color, para ver cuál lo excluye. Prueba el preset **Preciso** y el modelo **640 (más preciso)**. Los objetos muy pequeños, lejanos o tapados en parte pueden pasar inadvertidos.

**Se señalan objetos que no tienen nada que ver.** Sube la **Confianza mínima** o añade un filtro.

**El flujo RTSP no se abre.** Comprueba la dirección, el puerto, la ruta del flujo y las credenciales. Verifica que la cámara sea accesible desde la red del PC y que la misma dirección se abra en un reproductor como VLC.

**Con el escritorio no se encuentra nada.** Comprueba que has elegido el monitor o el área correctos: en el panel de vídeo debe aparecer lo que quieres analizar.

**Los fragmentos en directo van demasiado rápido o demasiado lento.** Ocurre cuando el ordenador no consigue analizar todos los fotogramas pedidos. Baja **Fotogramas por segundo** o elige un modelo más pequeño.

## 12. Licencias y créditos

MoveSpotter es software libre, distribuido con la licencia GNU GPL versión 3 con términos adicionales: la atribución al autor debe mantenerse y las versiones modificadas deben usar otro nombre y otro logotipo. Los modelos de la carpeta `models` son YOLOv8m de Ultralytics y tienen una licencia distinta, la GNU AGPL versión 3. Los detalles están en los archivos `LICENSE`, `NOTICE`, `THIRD_PARTY_LICENSES.md` y `models/NOTICE.md` distribuidos con el programa.

Autor: Andrea Cumini — andrea@osintinfo.net — <https://www.osintinfo.net>
