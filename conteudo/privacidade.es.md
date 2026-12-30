# Política de privacidad de Nicska

*Última actualización: 2026-12-30.*

Nicska es una aplicación gratuita y de código abierto (MIT) de cronómetro de tiro deportivo (shot timer). Esta política dice qué hace con sus datos: **casi nada sale de su dispositivo**.

## Qué guarda la app, y dónde
- **Intentos, recorridos, historial, puntuación y preferencias:** solo en el almacenamiento del dispositivo (IndexedDB y `localStorage` de la app).
- **Audio de los intentos** (grabado mientras el cronómetro escucha, para detectar el pitido y los disparos) y, si activa el modo "Audio + video", **video del intento**: solo en el dispositivo, fuera de la copia de seguridad de Android y del archivo JSON de respaldo. Solo entran en la **copia completa** (`.zip`) si usted la exporta (los videos, solo si los marca). Puede borrarlos en cualquier momento, y la retención por espacio y plazo (Ajustes → Retención) borra los antiguos.
- **Apodo y avatar del tirador** (opcionales): solo en el dispositivo.

## Qué NO hace la app
- No tiene cuenta, inicio de sesión, anuncios, rastreadores ni análisis de uso.
- **No accede a internet**: la aplicación no declara el permiso `INTERNET`. Nada se envía a servidores de Nicska (no existen).
- No lee contactos, ubicación ni archivos fuera de los que usted elija abrir.

## Permisos
- **Micrófono** (`RECORD_AUDIO`): oír el pitido y los disparos durante el intento; un servicio en primer plano mantiene la escucha con la pantalla bloqueada y muestra una notificación mientras tanto.
- **Servicio en primer plano** (`FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MICROPHONE` y `FOREGROUND_SERVICE_MEDIA_PLAYBACK`): seguir escuchando y reproducir el pitido con la app en segundo plano o la pantalla bloqueada.
- **Cámara** (`CAMERA`): solo en el modo "Audio + video", cuando toca Standby.
- **Notificaciones** (`POST_NOTIFICATIONS`): mostrar la notificación mientras el cronómetro escucha. **Mantener el dispositivo despierto** (`WAKE_LOCK`) y **ajustes de audio** (`MODIFY_AUDIO_SETTINGS`): para que el pitido y la escucha no fallen en medio del intento.
- **Acceso a No molestar** (`ACCESS_NOTIFICATION_POLICY`): solo si activas la opción de silenciar el teléfono mientras el timer está armado y concedes el acceso en los ajustes de Android. La app activa No molestar y lo desactiva al parar; no lee tus notificaciones.
- **Vibración** (`VIBRATE`) y **sensor de movimiento** (sin permiso): avisos por vibración y la función opcional de iniciar golpeando el teléfono.

## Cuándo algo sale del dispositivo
Solo cuando **usted** toca compartir o exportar (audio, video, respaldo JSON, copia completa `.zip` o subtítulos) y elige la aplicación de destino en la hoja del sistema; a partir de ahí valen las reglas de esa aplicación.

## Al filmar y grabar
Al grabar audio o video en el campo de tiro, otras personas pueden aparecer o ser oídas. Avise a quienes estén cerca y respete las reglas del club y la legislación local sobre imagen y voz.

## Niños
La app no recoge datos de nadie. El tema (tiro deportivo) está dirigido a adultos.

## Este sitio
nicska.app no usa cookies, anuncios ni herramientas de análisis. Su navegador guarda solo el tema (claro u oscuro) y el idioma que elija. Como cualquier servidor, el nuestro registra la dirección IP, la fecha y la página pedida, para seguridad y diagnóstico.

## Contacto y cambios
Dudas o pedidos: <contato@nicska.app>. Los problemas de la app también pueden informarse en <https://github.com/HyakoV3/nicska/issues> (sin datos personales). Los cambios en esta política aparecen en esta página, con la fecha arriba.
