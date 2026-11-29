# Aplicación a solicitudes de soporte

Un equipo de soporte quiere marcar solicitudes potencialmente urgentes para que una persona las revise primero. Se puede practicar con registros sintéticos con columnas como `servicio`, `canal`, `usuarios_afectados` y `descripcion`. La etiqueta `urgente` representa la prioridad asignada tras la revisión.

1. Crea ejemplos ficticios de solicitudes urgentes y ordinarias en varios servicios. Incluye casos ambiguos, como una incidencia que afecta a muchas personas durante una ventana de mantenimiento.
2. Compara la regresión logística con una referencia que prediga siempre la clase mayoritaria. Si incorporas el texto, añade TF-IDF como en la práctica de IMDb. Con datos históricos, reserva las solicitudes más recientes para evaluar.
3. Mide el *recall* de la clase urgente. Un falso negativo puede retrasar una intervención. Mide también la precisión de las alertas, porque demasiados falsos positivos saturan la cola.
4. Prueba distintos umbrales en validación y elige uno que el equipo pueda atender. Por ejemplo, compara qué opción detecta más urgencias con un máximo de 20 alertas de revisión al día. Evalúa el umbral elegido en un conjunto de prueba separado.

**Resultado del ejercicio.** Una tabla con métricas, volumen de alertas y ejemplos de errores para decidir si el modelo merece un piloto con revisión humana.
