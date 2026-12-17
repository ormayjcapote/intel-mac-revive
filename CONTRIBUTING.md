# Guía para Contribuir a IntelMac Revive

¡Gracias por querer ayudar a extender la vida útil de las Mac con procesador Intel!

## Cómo empezar
1. Haz un **Fork** del repositorio y clónalo localmente.
2. Ejecuta el servidor en modo desarrollo:
   ```bash
   python3 server.py
   ```
3. Abre `http://127.0.0.1:8765` en tu navegador.

## Principios del proyecto
- **Cero dependencias externas**: el backend debe mantenerse en Python 3 estándar para que funcione en cualquier Mac sin instalaciones previas.
- **Seguridad ante todo**: nunca eliminar archivos del sistema ni ejecutar comandos destructivos sin confirmación explícita del usuario.
- **Claridad para todos los niveles**: las explicaciones y guías deben ser comprensibles tanto para usuarios técnicos como no técnicos.

## Enviar un Pull Request
1. Crea una rama descriptiva (`feat/sensor-temperatura`, `fix/lectura-bateria`).
2. Prueba tus cambios en una Mac Intel real (indicando modelo y versión de macOS en el PR).
3. Abre un Pull Request explicando claramente qué problema resuelve tu cambio.
