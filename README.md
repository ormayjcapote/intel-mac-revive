<p align="center">
  <img src="assets/icon.png" alt="IntelMac Revive Icon" width="128" height="128" />
</p>

<h1 align="center">⚡ IntelMac Revive</h1>

<p align="center">
  <strong>Mantén tu Mac (Intel y Apple Silicon) rápida, segura y actualizada — con diagnóstico en vivo, limpieza segura y asistente OCLP para Macs Intel discontinuadas.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/macOS-Universal%20(Intel%20%2B%20Apple%20Silicon)-000000?logo=apple&logoColor=white" alt="macOS Universal Intel + Apple Silicon" />
  <img src="https://img.shields.io/badge/Python-3%20(Zero%20Deps)-3776AB?logo=python&logoColor=white" alt="Python 3 Zero Deps" />
  <img src="https://img.shields.io/badge/License-MIT-22c55e" alt="MIT License" />
  <img src="https://img.shields.io/badge/Privacy-100%25%20Local-3b82f6" alt="100% Local" />
  <a href="https://ormayjcapote.github.io/#app-intel-mac-revive">
    <img src="https://img.shields.io/badge/All%20Apps-Portal-00c4d6" alt="All Apps Portal" />
  </a>
</p>

---

## 💡 ¿Por qué existe IntelMac Revive?

Apple dejó sin soporte oficial de nuevas versiones de macOS a millones de Macs con procesador Intel completamente funcionales (como la **MacBook Pro 2017** que se quedó en macOS Ventura 13).

**IntelMac Revive** reúne en una sola aplicación ligera, gratuita y **100% local** todo lo que necesitas para resolver los problemas más comunes de una Mac Intel descontinuada:

- **📊 Panel de Salud en Tiempo Real**: modelo exacto, CPU Intel, uso de RAM, espacio libre en SSD, ciclos y condición de batería, y procesos con mayor consumo de CPU/RAM.
- **🚀 Asistente OpenCore Legacy Patcher (OCLP)**: verifica automáticamente si tu Mac está lista para actualizar a **macOS Sonoma (14) o Sequoia (15)** y te ofrece una guía paso a paso segura con enlaces oficiales.
- **🧹 Limpieza Segura de SSD**: analiza y elimina cachés temporales de usuario, logs antiguos y papelera sin tocar cachés críticas del sistema (`com.apple.*`).
- **⚙️ Optimización para Intel**: reduce animaciones, transparencias y retrasos del Dock para bajar la carga de la GPU Intel integrada, limpia caché DNS y busca actualizaciones de seguridad (`softwareupdate`).
- **🚦 Gestor de Apps de Inicio (`LaunchAgents`)**: habilita o deshabilita procesos en segundo plano que ralentizan el arranque.
- **🧰 Catálogo de Herramientas Esenciales**: navegadores seguros con soporte activo en Intel (Firefox, Brave), control térmico (Macs Fan Control), límite de carga de batería (AlDente), monitor de sistema (Stats), Homebrew y más.

---

## 📦 Instalación

### Opción 1: Instalador Universal `.dmg` (Recomendado — Intel + Apple Silicon)
1. Descarga [`IntelMac-Revive-1.0.0-Universal.dmg`](https://github.com/ormayjcapote/intel-mac-revive/releases/latest/download/IntelMac-Revive-1.0.0-Universal.dmg) (binario nativo Universal `x86_64` + `arm64`) desde la sección **Releases**.
2. Abre el `.dmg` y arrastra **IntelMac Revive.app** a tu carpeta **Applications**.
3. La primera vez, haz **clic derecho → Abrir** (al ser una app open-source sin firma de pago de Apple Developer).

### Opción 2: Compilar `.app` Universal o ejecutar desde el código fuente
No requiere instalar dependencias externas:

```bash
git clone https://github.com/ormayjcapote/intel-mac-revive.git
cd intel-mac-revive
./build_app.sh      # Compila IntelMac Revive.app Universal (x86_64 + arm64)
./build_dmg.sh      # Genera dist/IntelMac-Revive-1.0.0-Universal.dmg
# O ejecuta directamente el servidor local:
python3 server.py
```
Al ejecutar `python3 server.py` se abrirá automáticamente en `http://127.0.0.1:8765`.

---

## 🏗️ Arquitectura

```text
intel-mac-revive/
├── server.py                 # Backend local en Python 3 (stdlib, cero dependencias)
├── static/
│   ├── index.html            # Dashboard interactivo estilo macOS
│   ├── styles.css            # Tema oscuro moderno
│   └── app.js                # Lógica cliente y llamadas API
├── assets/
│   └── icon.png              # Icono de la aplicación
├── IntelMac Revive.app/      # Bundle macOS autocontenido con AppIcon.icns
├── GITHUB_LAUNCH_KIT.md      # Textos listos para difusión en GitHub y redes
├── CONTRIBUTING.md           # Guía de contribución
├── SECURITY.md               # Política de privacidad y seguridad
├── CHANGELOG.md              # Historial de versiones
└── LICENSE                   # Licencia MIT
```

---

## 🔒 Privacidad y Seguridad

- **100% local**: corre exclusivamente en `127.0.0.1`. No envía datos ni telemetría a internet.
- **Sin `sudo` obligatorio**: opera únicamente sobre carpetas y preferencias del usuario actual.
- Consulta [SECURITY.md](SECURITY.md) para más detalles.

---

## 🤝 Contribuir

¡Las contribuciones son bienvenidas! Lee [CONTRIBUTING.md](CONTRIBUTING.md) o abre un Issue para reportar errores o proponer nuevas herramientas para Macs Intel.

## 📄 Licencia

Distribuido bajo licencia **MIT**. Consulta [LICENSE](LICENSE) para más información.

---

🌐 **Más apps gratuitas y open source:** [ormayjcapote.github.io](https://ormayjcapote.github.io/)
