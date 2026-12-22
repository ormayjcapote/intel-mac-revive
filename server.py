#!/usr/bin/env python3
"""
IntelMac Revive - Backend Server
Zero-dependency local server for Intel Mac diagnostics, maintenance,
optimization, OCLP readiness, and software continuity.
"""

import json
import os
import platform
import plistlib
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

APP_NAME = "IntelMac Revive"
APP_VERSION = "1.0.0"
HOST = "127.0.0.1"
PORT = int(os.environ.get("INTELMAC_PORT", "8765"))
BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


def run_cmd(cmd, timeout=15):
    """Run a shell command safely and return (ok, stdout, stderr)."""
    try:
        res = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return res.returncode == 0, res.stdout.strip(), res.stderr.strip()
    except subprocess.TimeoutExpired:
        return False, "", "Tiempo de espera agotado."
    except Exception as exc:
        return False, "", str(exc)


def human_bytes(num):
    if num is None:
        return "0 B"
    num = float(num)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(num) < 1024.0:
            return f"{num:.1f} {unit}"
        num /= 1024.0
    return f"{num:.1f} PB"


def get_system_overview():
    """Collect hardware, macOS version, CPU, RAM, and disk info."""
    ok_sw, sw_out, _ = run_cmd(["sw_vers"])
    sw_info = {}
    if ok_sw:
        for line in sw_out.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                sw_info[k.strip()] = v.strip()

    _, model_id, _ = run_cmd(["sysctl", "-n", "hw.model"])
    _, cpu_brand, _ = run_cmd(["sysctl", "-n", "machdep.cpu.brand_string"])
    _, cpu_cores, _ = run_cmd(["sysctl", "-n", "hw.physicalcpu"])
    _, cpu_threads, _ = run_cmd(["sysctl", "-n", "hw.logicalcpu"])
    _, mem_bytes_str, _ = run_cmd(["sysctl", "-n", "hw.memsize"])
    _, uptime_out, _ = run_cmd(["uptime"])

    mem_total = int(mem_bytes_str) if mem_bytes_str.isdigit() else 0

    # Disk usage for root volume
    disk = shutil.disk_usage("/")
    disk_total = disk.total
    disk_used = disk.used
    disk_free = disk.free
    disk_pct = round((disk_used / disk_total) * 100, 1) if disk_total else 0

    # Memory pressure / usage via vm_stat
    mem_used_pct = 0
    mem_used_bytes = 0
    ok_vm, vm_out, _ = run_cmd(["vm_stat"])
    if ok_vm and mem_total > 0:
        page_size = 4096
        m_ps = re.search(r"page size of (\d+) bytes", vm_out)
        if m_ps:
            page_size = int(m_ps.group(1))
        pages = {}
        for line in vm_out.splitlines():
            m = re.match(r"(.+?):\s+(\d+)\.", line)
            if m:
                pages[m.group(1).strip()] = int(m.group(2))
        active = pages.get("Pages active", 0)
        wired = pages.get("Pages wired down", 0)
        compressed = pages.get("Pages occupied by compressor", 0)
        mem_used_bytes = (active + wired + compressed) * page_size
        mem_used_pct = min(100.0, round((mem_used_bytes / mem_total) * 100, 1))

    # CPU load average
    load_avg = os.getloadavg() if hasattr(os, "getloadavg") else (0.0, 0.0, 0.0)

    # Check if Homebrew is installed (Intel & Apple Silicon paths)
    brew_installed = (
        shutil.which("brew") is not None
        or Path("/opt/homebrew/bin/brew").exists()
        or Path("/usr/local/bin/brew").exists()
    )
    oclp_installed = Path("/Applications/OpenCore-Patcher.app").exists()

    # Determine Apple architecture (Intel x86_64 & Apple Silicon arm64)
    macos_ver = sw_info.get("ProductVersion", platform.mac_ver()[0])
    arch = platform.machine()
    is_intel = arch == "x86_64"
    is_apple_silicon = arch == "arm64"

    return {
        "app_name": APP_NAME,
        "app_version": APP_VERSION,
        "hostname": platform.node(),
        "arch": arch,
        "is_intel": is_intel,
        "is_apple_silicon": is_apple_silicon,
        "model_id": model_id or ("Apple Silicon Mac" if is_apple_silicon else "Mac Intel"),
        "cpu_brand": cpu_brand or ("Apple Silicon" if is_apple_silicon else "Intel CPU"),
        "cpu_cores": int(cpu_cores) if cpu_cores.isdigit() else 0,
        "cpu_threads": int(cpu_threads) if cpu_threads.isdigit() else 0,
        "macos_name": sw_info.get("ProductName", "macOS"),
        "macos_version": macos_ver,
        "macos_build": sw_info.get("BuildVersion", ""),
        "mem_total_bytes": mem_total,
        "mem_total_human": human_bytes(mem_total),
        "mem_used_bytes": mem_used_bytes,
        "mem_used_human": human_bytes(mem_used_bytes),
        "mem_used_pct": mem_used_pct,
        "disk_total_bytes": disk_total,
        "disk_total_human": human_bytes(disk_total),
        "disk_used_bytes": disk_used,
        "disk_used_human": human_bytes(disk_used),
        "disk_free_bytes": disk_free,
        "disk_free_human": human_bytes(disk_free),
        "disk_used_pct": disk_pct,
        "load_avg": [round(x, 2) for x in load_avg],
        "uptime": uptime_out,
        "brew_installed": brew_installed,
        "oclp_installed": oclp_installed,
        "timestamp": datetime.now().isoformat(),
    }


def get_battery_health():
    """Read battery status, cycle count, condition, and temperature."""
    ok_pm, pm_out, _ = run_cmd(["pmset", "-g", "batt"])
    ok_sp, sp_out, _ = run_cmd(["system_profiler", "SPPowerDataType", "-json"], timeout=20)

    info = {
        "present": False,
        "charge_pct": None,
        "status": "Desconocido",
        "cycle_count": None,
        "condition": "Desconocida",
        "max_capacity_pct": None,
        "charging": False,
        "power_source": "Desconocida",
        "tips": [],
    }

    if ok_pm:
        if "AC Power" in pm_out:
            info["power_source"] = "Corriente AC"
        elif "Battery Power" in pm_out:
            info["power_source"] = "Batería"
        m_pct = re.search(r"(\d+)%", pm_out)
        if m_pct:
            info["present"] = True
            info["charge_pct"] = int(m_pct.group(1))
        if "charging;" in pm_out and "discharging" not in pm_out:
            info["charging"] = True
            info["status"] = "Cargando"
        elif "charged;" in pm_out:
            info["status"] = "Cargada"
        elif "discharging;" in pm_out:
            info["status"] = "En batería"

    if ok_sp and sp_out:
        try:
            data = json.loads(sp_out)
            items = data.get("SPPowerDataType", [])
            for item in items:
                if item.get("_name") == "spbattery_information":
                    info["present"] = True
                    health = item.get("sppower_battery_health_info", {})
                    info["cycle_count"] = health.get("sppower_battery_cycle_count")
                    info["condition"] = health.get("sppower_battery_health", info["condition"])
                    max_cap = health.get("sppower_battery_health_maximum_capacity")
                    if max_cap:
                        info["max_capacity_pct"] = max_cap
                    charge_info = item.get("sppower_battery_charge_info", {})
                    if info["charge_pct"] is None and "sppower_battery_state_of_charge" in charge_info:
                        info["charge_pct"] = charge_info.get("sppower_battery_state_of_charge")
        except Exception:
            pass

    cycles = info.get("cycle_count")
    if isinstance(cycles, int):
        if cycles > 800:
            info["tips"].append("Tu batería supera los 800 ciclos. Considera calibrarla o planificar un reemplazo pronto.")
        elif cycles > 500:
            info["tips"].append("Tu batería tiene uso moderado-alto. Mantener la carga entre 20% y 80% alarga su vida útil.")
        else:
            info["tips"].append("El conteo de ciclos está en un rango saludable.")

    info["tips"].append("Usa apps como AlDente para limitar la carga al 80% si la usas conectada todo el día.")
    return info


def get_top_processes(limit=12):
    """Return top CPU and memory consuming processes."""
    ok, out, _ = run_cmd(["ps", "-Ao", "pid,pcpu,pmem,comm", "-r"])
    procs = []
    if ok:
        lines = out.splitlines()[1:]
        for line in lines[:limit]:
            parts = line.strip().split(None, 3)
            if len(parts) == 4:
                pid, pcpu, pmem, comm = parts
                procs.append({
                    "pid": int(pid) if pid.isdigit() else 0,
                    "cpu": float(pcpu),
                    "mem": float(pmem),
                    "name": os.path.basename(comm),
                    "path": comm,
                })
    return procs


def dir_size(path: Path):
    total = 0
    count = 0
    if not path.exists():
        return 0, 0
    for root, _, files in os.walk(path, onerror=lambda e: None):
        for f in files:
            fp = Path(root) / f
            try:
                if not fp.is_symlink():
                    total += fp.stat().st_size
                    count += 1
            except OSError:
                pass
    return total, count


def scan_cleanup():
    """Scan safe-to-clean user directories and report reclaimable space."""
    home = Path.home()
    targets = [
        {
            "id": "user_caches",
            "name": "Cachés de usuario",
            "path": str(home / "Library/Caches"),
            "description": "Archivos temporales creados por aplicaciones. macOS los regenera automáticamente cuando los necesita.",
            "risk": "Bajo",
        },
        {
            "id": "user_logs",
            "name": "Registros (Logs) de usuario",
            "path": str(home / "Library/Logs"),
            "description": "Archivos de registro antiguos de aplicaciones y diagnósticos.",
            "risk": "Bajo",
        },
        {
            "id": "trash",
            "name": "Papelera",
            "path": str(home / ".Trash"),
            "description": "Archivos eliminados que aún ocupan espacio en el SSD.",
            "risk": "Medio",
        },
    ]

    results = []
    total_bytes = 0
    for t in targets:
        p = Path(t["path"])
        size, count = dir_size(p)
        total_bytes += size
        results.append({
            **t,
            "size_bytes": size,
            "size_human": human_bytes(size),
            "file_count": count,
        })

    return {
        "targets": results,
        "total_reclaimable_bytes": total_bytes,
        "total_reclaimable_human": human_bytes(total_bytes),
    }


def run_cleanup(target_ids):
    """Safely clean selected user directories."""
    home = Path.home()
    allowed = {
        "user_caches": home / "Library/Caches",
        "user_logs": home / "Library/Logs",
        "trash": home / ".Trash",
    }

    freed = 0
    removed_items = 0
    errors = []

    for tid in target_ids:
        target_dir = allowed.get(tid)
        if not target_dir or not target_dir.exists():
            continue
        for item in target_dir.iterdir():
            # Skip Apple critical system caches if any
            if tid == "user_caches" and item.name.startswith("com.apple."):
                continue
            try:
                if item.is_dir() and not item.is_symlink():
                    sz, _ = dir_size(item)
                    shutil.rmtree(item, ignore_errors=False)
                    freed += sz
                    removed_items += 1
                else:
                    sz = item.stat().st_size if not item.is_symlink() else 0
                    item.unlink()
                    freed += sz
                    removed_items += 1
            except Exception as exc:
                errors.append(f"{item.name}: {exc}")

    return {
        "ok": True,
        "freed_bytes": freed,
        "freed_human": human_bytes(freed),
        "removed_items": removed_items,
        "errors_count": len(errors),
        "sample_errors": errors[:5],
    }


def get_launch_agents():
    """List user LaunchAgents so user can see what starts automatically."""
    agents_dir = Path.home() / "Library/LaunchAgents"
    disabled_dir = Path.home() / "Library/LaunchAgents_Disabled_IntelMacRevive"
    agents = []

    for folder, enabled in [(agents_dir, True), (disabled_dir, False)]:
        if not folder.exists():
            continue
        for plist_path in sorted(folder.glob("*.plist")):
            label = plist_path.stem
            program = ""
            try:
                with open(plist_path, "rb") as f:
                    pl = plistlib.load(f)
                    label = pl.get("Label", label)
                    prog = pl.get("Program") or (pl.get("ProgramArguments") or [""])[0]
                    program = str(prog)
            except Exception:
                pass
            agents.append({
                "filename": plist_path.name,
                "label": label,
                "program": program,
                "enabled": enabled,
            })
    return agents


def toggle_launch_agent(filename, enable):
    """Enable or disable a user LaunchAgent by moving it safely."""
    if "/" in filename or ".." in filename or not filename.endswith(".plist"):
        return {"ok": False, "error": "Nombre de archivo no válido."}

    agents_dir = Path.home() / "Library/LaunchAgents"
    disabled_dir = Path.home() / "Library/LaunchAgents_Disabled_IntelMacRevive"
    agents_dir.mkdir(parents=True, exist_ok=True)
    disabled_dir.mkdir(parents=True, exist_ok=True)

    if enable:
        src = disabled_dir / filename
        dst = agents_dir / filename
    else:
        src = agents_dir / filename
        dst = disabled_dir / filename

    if not src.exists():
        return {"ok": False, "error": "No se encontró el agente especificado."}

    try:
        if not enable:
            run_cmd(["launchctl", "unload", str(src)])
        shutil.move(str(src), str(dst))
        if enable:
            run_cmd(["launchctl", "load", str(dst)])
        return {"ok": True, "filename": filename, "enabled": enable}
    except Exception as exc:
        return {"ok": False, "error": str(exc)}


def get_oclp_readiness():
    """Check readiness for OpenCore Legacy Patcher (macOS Sonoma / Sequoia)."""
    overview = get_system_overview()
    free_gb = round(overview["disk_free_bytes"] / (1024 ** 3), 1)
    model = overview["model_id"]

    # MacBookPro14,1 / 14,2 / 14,3 are 2017 models
    is_mbp_2017 = model.startswith("MacBookPro14,")
    has_enough_space = free_gb >= 35.0
    is_intel = overview["is_intel"]

    checks = [
        {
            "title": "Arquitectura Intel x86_64",
            "ok": is_intel,
            "detail": f"Detectado: {overview['arch']} ({model})",
        },
        {
            "title": "Espacio libre en disco (mín. 35 GB recomendados)",
            "ok": has_enough_space,
            "detail": f"Disponible: {free_gb} GB",
        },
        {
            "title": "OpenCore Legacy Patcher instalado",
            "ok": overview["oclp_installed"],
            "detail": "Instalado en /Applications" if overview["oclp_installed"] else "No instalado aún (descarga oficial abajo)",
        },
    ]

    notes = []
    if is_mbp_2017:
        notes.append("Tu MacBook Pro 2017 (MacBookPro14,x) tiene excelente compatibilidad con OpenCore Legacy Patcher para ejecutar macOS Sonoma (14) y Sequoia (15).")
        notes.append("Al instalar con OCLP, recuerda aplicar los 'Post-Install Root Patches' para aceleración gráfica Intel Iris Plus y Wi-Fi/Audio.")
    else:
        notes.append(f"Modelo detectado: {model}. Consulta la lista oficial de soporte de OCLP para verificar parches específicos de tu GPU/Wi-Fi.")

    return {
        "model_id": model,
        "is_mbp_2017": is_mbp_2017,
        "free_gb": free_gb,
        "macos_version": overview["macos_version"],
        "checks": checks,
        "notes": notes,
        "steps": [
            "1. Haz un respaldo completo con Time Machine en un disco externo.",
            "2. Prepara una memoria USB de al menos 16 GB (32 GB recomendado).",
            "3. Descarga OpenCore Legacy Patcher desde el repositorio oficial de GitHub (dortania/OpenCore-Legacy-Patcher).",
            "4. En OCLP, elige 'Create macOS Installer' para descargar macOS Sonoma o Sequoia y grabarlo en el USB.",
            "5. Selecciona 'Build and Install OpenCore' hacia la memoria USB.",
            "6. Reinicia manteniendo presionada la tecla Option (⌥), elige 'EFI Boot' y luego el instalador de macOS.",
            "7. Tras iniciar el nuevo macOS, abre OCLP y ejecuta 'Post-Install Root Patch' e instala OpenCore en el SSD interno.",
        ],
        "official_url": "https://dortania.github.io/OpenCore-Legacy-Patcher/",
        "releases_url": "https://github.com/dortania/OpenCore-Legacy-Patcher/releases",
    }


def get_optimizations_status():
    """Read current macOS UI/performance optimization flags."""
    def read_bool(domain, key):
        ok, out, _ = run_cmd(["defaults", "read", domain, key])
        return ok and out.strip() in ("1", "true", "TRUE")

    return [
        {
            "id": "reduce_motion",
            "title": "Reducir movimiento y animaciones",
            "description": "Disminuye la carga en la GPU Intel integrada al cambiar de escritorios y abrir ventanas.",
            "enabled": read_bool("com.apple.universalaccess", "reduceMotion"),
        },
        {
            "id": "reduce_transparency",
            "title": "Reducir transparencias",
            "description": "Mejora notablemente la fluidez visual y reduce el consumo de energía en Mac Intel.",
            "enabled": read_bool("com.apple.universalaccess", "reduceTransparency"),
        },
        {
            "id": "fast_dock",
            "title": "Dock sin retraso de animación",
            "description": "Hace que el Dock aparezca instantáneamente al acercar el cursor.",
            "enabled": read_bool("com.apple.dock", "autohide-time-modifier"),
        },
    ]


def apply_optimization(opt_id, enable):
    """Apply safe user-level macOS performance tweaks."""
    if opt_id == "reduce_motion":
        val = "true" if enable else "false"
        ok, _, err = run_cmd(["defaults", "write", "com.apple.universalaccess", "reduceMotion", "-bool", val])
        return {"ok": ok, "message": "Configuración de movimiento actualizada (puede requerir cerrar sesión para aplicarse en todas las apps)." if ok else err}
    elif opt_id == "reduce_transparency":
        val = "true" if enable else "false"
        ok, _, err = run_cmd(["defaults", "write", "com.apple.universalaccess", "reduceTransparency", "-bool", val])
        return {"ok": ok, "message": "Transparencias actualizadas." if ok else err}
    elif opt_id == "fast_dock":
        if enable:
            run_cmd(["defaults", "write", "com.apple.dock", "autohide-delay", "-float", "0"])
            ok, _, err = run_cmd(["defaults", "write", "com.apple.dock", "autohide-time-modifier", "-float", "0.15"])
        else:
            run_cmd(["defaults", "delete", "com.apple.dock", "autohide-delay"])
            ok, _, err = run_cmd(["defaults", "delete", "com.apple.dock", "autohide-time-modifier"])
            ok = True
        run_cmd(["killall", "Dock"])
        return {"ok": ok, "message": "Dock reiniciado con nueva configuración." if ok else err}
    elif opt_id == "flush_dns":
        ok, out, err = run_cmd(["dscacheutil", "-flushcache"])
        return {"ok": ok, "message": "Caché DNS de usuario limpiada correctamente." if ok else err}
    elif opt_id == "check_updates":
        ok, out, err = run_cmd(["softwareupdate", "-l"], timeout=30)
        msg = out or err or "No se encontraron actualizaciones pendientes."
        return {"ok": True, "message": msg}
    else:
        return {"ok": False, "message": "Optimización desconocida."}


def get_essential_tools():
    """Curated catalog of essential software for Intel Macs to stay modern & secure."""
    return [
        {
            "category": "Navegadores Seguros (Alternativas a Safari antiguo)",
            "items": [
                {
                    "name": "Firefox",
                    "desc": "Recibe parches de seguridad constantes en macOS Ventura e Intel. Excelente privacidad.",
                    "url": "https://www.mozilla.org/firefox/mac/",
                    "brew": "brew install --cask firefox",
                },
                {
                    "name": "Brave Browser",
                    "desc": "Basado en Chromium con bloqueador de anuncios nativo: ahorra CPU y batería en Mac Intel.",
                    "url": "https://brave.com/download/",
                    "brew": "brew install --cask brave-browser",
                },
            ],
        },
        {
            "category": "Control Térmico, Batería y Monitoreo",
            "items": [
                {
                    "name": "Macs Fan Control",
                    "desc": "Controla los ventiladores de tu MacBook Pro Intel para evitar sobrecalentamiento y thermal throttling.",
                    "url": "https://crystalidea.com/macs-fan-control",
                    "brew": "brew install --cask macs-fan-control",
                },
                {
                    "name": "AlDente",
                    "desc": "Limita la carga máxima de la batería (ej. 80%) para prolongar su vida útil por años.",
                    "url": "https://apphousekitchen.com/",
                    "brew": "brew install --cask aldente",
                },
                {
                    "name": "Stats",
                    "desc": "Monitor gratuito y open-source de CPU, temperatura, ventiladores y RAM en la barra de menú.",
                    "url": "https://github.com/exelban/stats",
                    "brew": "brew install --cask stats",
                },
            ],
        },
        {
            "category": "Actualización de macOS y Paquetes",
            "items": [
                {
                    "name": "OpenCore Legacy Patcher (OCLP)",
                    "desc": "Permite instalar versiones modernas de macOS (Sonoma/Sequoia) en Mac Intel descontinuadas.",
                    "url": "https://github.com/dortania/OpenCore-Legacy-Patcher/releases",
                    "brew": "brew install --cask opencore-patcher",
                },
                {
                    "name": "Homebrew",
                    "desc": "El gestor de paquetes esencial para instalar y mantener miles de apps actualizadas en Intel.",
                    "url": "https://brew.sh/",
                    "brew": '/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"',
                },
            ],
        },
        {
            "category": "Productividad y Multimedia Ligera",
            "items": [
                {
                    "name": "LibreOffice",
                    "desc": "Suite ofimática completa, gratuita y con soporte activo para Mac Intel.",
                    "url": "https://www.libreoffice.org/download/download-libreoffice/",
                    "brew": "brew install --cask libreoffice",
                },
                {
                    "name": "IINA",
                    "desc": "Reproductor multimedia moderno, ligero y nativo para macOS (mejor que QuickTime).",
                    "url": "https://iina.io/",
                    "brew": "brew install --cask iina",
                },
            ],
        },
    ]


class RequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass  # Keep console clean

    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def serve_static(self, rel_path):
        if rel_path == "/" or rel_path == "":
            rel_path = "index.html"
        else:
            rel_path = rel_path.lstrip("/")
        target = (STATIC_DIR / rel_path).resolve()
        if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
            self.send_error(404, "Not Found")
            return

        mime = "application/octet-stream"
        if target.suffix == ".html":
            mime = "text/html; charset=utf-8"
        elif target.suffix == ".css":
            mime = "text/css; charset=utf-8"
        elif target.suffix == ".js":
            mime = "application/javascript; charset=utf-8"
        elif target.suffix == ".svg":
            mime = "image/svg+xml"
        elif target.suffix == ".png":
            mime = "image/png"

        content = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/overview":
            self.send_json(get_system_overview())
        elif path == "/api/battery":
            self.send_json(get_battery_health())
        elif path == "/api/processes":
            self.send_json({"processes": get_top_processes()})
        elif path == "/api/cleanup/scan":
            self.send_json(scan_cleanup())
        elif path == "/api/launch-agents":
            self.send_json({"agents": get_launch_agents()})
        elif path == "/api/oclp":
            self.send_json(get_oclp_readiness())
        elif path == "/api/optimizations":
            self.send_json({"optimizations": get_optimizations_status()})
        elif path == "/api/tools":
            self.send_json({"categories": get_essential_tools()})
        else:
            self.serve_static(path)

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except Exception:
            payload = {}

        if path == "/api/cleanup/run":
            ids = payload.get("targets", [])
            self.send_json(run_cleanup(ids))
        elif path == "/api/launch-agents/toggle":
            res = toggle_launch_agent(payload.get("filename", ""), bool(payload.get("enable", False)))
            self.send_json(res)
        elif path == "/api/optimizations/apply":
            res = apply_optimization(payload.get("id", ""), bool(payload.get("enable", True)))
            self.send_json(res)
        elif path == "/api/open-url":
            url = payload.get("url", "")
            if url.startswith("https://") or url.startswith("http://"):
                webbrowser.open(url)
                self.send_json({"ok": True})
            else:
                self.send_json({"ok": False, "error": "URL inválida"}, status=400)
        else:
            self.send_json({"ok": False, "error": "Endpoint no encontrado"}, status=404)


def main():
    open_browser = "--no-browser" not in sys.argv
    server = ThreadingHTTPServer((HOST, PORT), RequestHandler)
    url = f"http://{HOST}:{PORT}"
    print(f"[{APP_NAME} v{APP_VERSION}] Corriendo en {url}")
    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCerrando servidor...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
