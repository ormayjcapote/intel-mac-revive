# Changelog

Todos los cambios notables de **IntelMac Revive** se documentan en este archivo.

## [1.0.0] - 2026-12-17
### Agregado
- **Panel General en tiempo real**: lectura de modelo exacto, CPU Intel, uso de RAM, espacio en SSD, salud/ciclos de batería y procesos con mayor consumo.
- **Asistente OpenCore Legacy Patcher (OCLP)**: detección automática de compatibilidad (incluyendo `MacBookPro14,x` 2017), verificación de espacio libre y guía paso a paso para instalar macOS Sonoma/Sequoia.
- **Limpieza Segura**: escaneo y limpieza de cachés de usuario (`~/Library/Caches`), logs (`~/Library/Logs`) y papelera sin tocar archivos críticos de macOS.
- **Optimización para Intel**: ajustes de usuario para reducir movimiento, transparencias, animación del Dock, limpieza de caché DNS y verificador de actualizaciones (`softwareupdate -l`).
- **Gestor de LaunchAgents**: habilitación y deshabilitación segura de agentes de inicio de usuario.
- **Catálogo de Herramientas Esenciales**: enlaces oficiales y comandos Homebrew para navegadores seguros, control térmico y utilidades ligeras.
- **Instalador macOS `.dmg` autocontenido** con `IntelMac Revive.app` e icono nativo `.icns`.
