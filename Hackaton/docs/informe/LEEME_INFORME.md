# Informe actualizado de FuegoClaro

Fuente principal: `Informe_FuegoClaro_actualizado.tex`, basada en el LaTeX enviado por Erick. Conserva sus nombres y estructura de 17 secciones; amplía la declaración de Codex, OpenCode y Antigravity, incorpora el despliegue público, la licencia MIT y los cambios del código 48de8aa.

## Compilación

Importar el ZIP en Overleaf y elegir `Informe_FuegoClaro_actualizado.tex` como documento principal. Mantener `capturas_actualizadas/` junto a la fuente. Compilar con pdfLaTeX dos veces para resolver índices y referencias.

El PDF actualizado se compiló con pdfLaTeX local: 56 páginas, índices resueltos y sin desbordamientos de cajas en el registro final. Se revisaron visualmente las páginas renderizadas. El compilador integrado no pudo descargar su paquete base, por lo que se utilizó la instalación local existente.

## Evidencia

Las cinco capturas locales son de la revisión anterior. Las capturas `dashboard_publico.png` y `calendario_publico.png` corresponden al acceso público del 15 de noviembre de 2026. El dashboard mostró 17.562 detecciones en el periodo 2025-11-13 a 2026-11-12. El mapa público mostró un error de conexión al backend; el commit desplegado no se verificó.

Las 38 pruebas aprobadas del backend corresponden a la revisión previa f149770 y no se repitieron después del último pull. Las cifras y métricas se conservan con su procedencia en `verificacion_informe.json`. El código local actual es 48de8aa. El ZIP no contiene credenciales ni el dataset completo.

Aplicación: https://fuegoclaro-frontend.onrender.com/?start=2025-11-13&end=2026-11-12
Repositorio: https://github.com/Jdquimbiulco/FuegoClaro
Licencia MIT: https://github.com/Jdquimbiulco/FuegoClaro/blob/main/LICENSE

Los archivos preexistentes `Informe_FuegoClaro.tex` e `Informe_FuegoClaro.pdf` no se modificaron.
