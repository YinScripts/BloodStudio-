# BloodStudio para Android — prototipo 0.8

Prototipo independiente de editor para celular, escrito en Blood con Blood Native. Permite un proyecto local, hasta cinco cubos, seleccion, movimiento, duplicacion, borrado, cambio de tamano y color, deshacer y rehacer. La interfaz horizontal presenta la escena y un panel de herramientas desplazable. Tiene una camara con cuatro posiciones y dibuja una perspectiva mediante SVG. No utiliza un motor 3D de GPU ni reproduce Roblox Studio.

## Modelo Roblox XML

La opcion **Compartir archivo .rbxmx** prepara un archivo temporal en la cache de la app y solicita al sistema que abra el menu para compartirlo. Es necesario elegir una app o destino para conservarlo; Android puede borrar la cache. No publica en Roblox. Genera un Model con cubos Part anclados y conserva posicion, tamano y color. No soporta otras clases, rotaciones, scripts ni importar modelos. El codigo Blood genera el XML; un pequeno puente de JavaScript usa expo-file-system y expo-sharing para escribirlo y compartirlo. Este flujo aun no se ha probado en un dispositivo Android.

Un fixture generado con `model_xml` se incluye en `fixtures/modelo_ejemplo.rbxmx`. Se verifico con Rojo 7.8.1 que puede leerlo y volver a escribirlo, conservando dos piezas, nombre, posicion, tamano, color y anclaje. Esto no equivale a una prueba en Roblox Studio.

```sh
python3 tools/verify_export.py
python3 tools/verify_export.py --rojo /ruta/al/rojo
```

## Guardado

El guardado local usa el almacenamiento de Blood Native; la pantalla indica que se solicito guardar, no que el dispositivo haya confirmado la escritura. Se bloquea si la lectura falla o los datos son invalidos. El historial no se conserva al cerrar. El almacenamiento real de Android todavia no fue probado.

## Verificacion

Blood 0.0.23: `blood check` aprobado; 20 pruebas Blood Native pasaron. El puente de archivos paso 2 pruebas de JavaScript con servicios simulados; el menu de compartir no se probo en Android. GitHub Actions genero un APK de prueba para Android arm64 con el bundle integrado; todavia no se probo visualmente ni se valido su funcionamiento en un telefono.

## Preparacion

Necesita Node, Blood 0.0.23, Blood Native 0.2.2 y herramientas Android compatibles. Consulte https://github.com/erkamyaman/blood-native

```sh
npm ci
npm run doctor
npm test
npm run test:bridge
npx expo run:android
```

Cambiar el identificador provisional `com.example.bloodstudio` y configurar firma antes de distribuir. Aun faltan visor 3D real, importacion de archivos Roblox, editor Luau, fisica, iluminacion, Toolbox, cuentas y publicacion.

## Referencias y licencias

La logica de anclaje movil en `src/mobile_layout.blood` se adapto de [rustudio](https://github.com/rustudio-org/rustudio/blob/a00f0eb849499ad604bdab700d1cd259e004e2df/crates/rustudio-core/src/mobile_layout.rs), bajo GPL-3.0-only. La adaptacion fue realizada el 30 de diciembre de 2026. BloodStudio se distribuye bajo GPL-3.0-only; consulte `LICENSE`. La funcion ubica el control de camara dentro de la vista del editor. La personalizacion de controles aun no esta implementada.

Formato XML consultado: https://dom.rojo.space/xml . La plantilla MIT de Blood Native se acredita en LICENSE.blood-native-template; las dependencias tienen licencias propias.

## Compilacion experimental en GitHub

El archivo `.github/workflows/android-preview.yml` prepara una compilacion desde Actions en Linux; puede ejecutarse manualmente y tambien se ejecuta al modificar el workflow. Fija Blood 0.0.23 y comprueba su SHA-256; descarga dependencias, ejecuta pruebas y solicita un APK arm64. La primera compilacion finalizo correctamente en GitHub Actions. La compilacion `release` generada por Expo usa una clave de depuracion: es solo para pruebas, no sirve como version de publicacion. El artefacto contiene el codigo de la app, no necesita un servidor Metro para ejecutarse.
