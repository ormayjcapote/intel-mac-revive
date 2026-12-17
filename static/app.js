const PAYPAL_EMAIL = "ormayjcapote@gmail.com";
const PAYPAL_URL = "https://www.paypal.com/cgi-bin/webscr?cmd=_donations&business=ormayjcapote%40gmail.com&currency_code=USD&item_name=IntelMac+Revive+Support";

const I18N = {
  es: {
    brand_sub: "Edición Intel x86_64",
    nav_dashboard: "📊 Panel General",
    nav_oclp: "🚀 Actualizar macOS (OCLP)",
    nav_cleanup: "🧹 Limpieza Segura",
    nav_optimize: "⚙️ Optimización Intel",
    nav_startup: "🚦 Apps de Inicio",
    nav_tools: "🧰 Herramientas Esenciales",
    donate_title: "☕ Apoyar al desarrollador",
    donate_btn: "Donar",
    copy_btn: "Copiar",
    btn_refresh: "↻ Actualizar",
    theme_to_light: "☀️ Claro",
    theme_to_dark: "🌙 Oscuro",
    card_cpu: "Procesador y Modelo",
    card_ram: "Memoria RAM",
    card_disk: "Almacenamiento SSD",
    card_batt: "Salud de Batería",
    proc_title: "🔥 Procesos con mayor consumo",
    proc_desc: "Detecta qué aplicaciones están calentando tu CPU Intel o consumiendo RAM.",
    th_proc: "Proceso",
    batt_tips_title: "🔋 Recomendaciones para tu Batería",
    sw_status_title: "🛡️ Estado de Software",
    btn_check_updates: "Buscar actualizaciones de macOS",
    oclp_title: "🚀 Asistente OpenCore Legacy Patcher (OCLP)",
    oclp_desc: "Con OpenCore Legacy Patcher (open-source), puedes instalar macOS Sonoma (14) o Sequoia (15) de forma segura en tu Mac Intel descontinuada.",
    oclp_steps_title: "Guía Paso a Paso Segura",
    btn_oclp_dl: "Descargar OCLP Oficial (GitHub)",
    btn_oclp_docs: "Abrir Guía Oficial Dortania",
    cleanup_title: "🧹 Escáner y Limpieza Segura",
    cleanup_desc: "Libera espacio en tu SSD eliminando cachés temporales de usuario y logs sin tocar archivos del sistema.",
    btn_rescan: "↻ Volver a escanear",
    btn_run_cleanup: "Limpiar elementos seleccionados",
    opt_title: "⚙️ Optimizaciones para Mac Intel",
    opt_desc: "Ajustes seguros a nivel de usuario para reducir carga en la GPU Intel integrada y hacer tu Mac más ágil.",
    quick_maint: "Mantenimiento Rápido",
    btn_flush_dns: "🌐 Limpiar caché DNS",
    startup_title: "🚦 Agentes de Inicio del Usuario (LaunchAgents)",
    startup_desc: "Desactiva procesos en segundo plano que ralentizan el arranque y consumen batería. Puedes reactivarlos cuando quieras.",
    tools_title: "🧰 Herramientas Esenciales para Mac Intel",
    tools_desc: "Software moderno, ligero y con soporte activo para mantener tu MacBook Intel segura y productiva por años.",
    tabs: {
      dashboard: ["Panel General", "Salud en tiempo real de tu MacBook Intel"],
      oclp: ["Actualizar macOS (OCLP)", "Instala macOS Sonoma o Sequoia en tu Mac Intel"],
      cleanup: ["Limpieza Segura", "Recupera espacio en disco sin arriesgar tu sistema"],
      optimize: ["Optimización Intel", "Ajustes para mayor fluidez y menor calor"],
      startup: ["Apps de Inicio", "Controla qué procesos arrancan con tu Mac"],
      tools: ["Herramientas Esenciales", "Software moderno y seguro para Mac Intel"],
    },
    copied_paypal: "Correo de PayPal copiado: " + PAYPAL_EMAIL,
    opening_paypal: "Abriendo PayPal para apoyar el proyecto...",
    refreshed: "Datos actualizados",
  },
  en: {
    brand_sub: "Intel x86_64 Edition",
    nav_dashboard: "📊 Dashboard",
    nav_oclp: "🚀 Upgrade macOS (OCLP)",
    nav_cleanup: "🧹 Safe Cleaner",
    nav_optimize: "⚙️ Intel Optimization",
    nav_startup: "🚦 Startup Apps",
    nav_tools: "🧰 Essential Tools",
    donate_title: "☕ Support the Developer",
    donate_btn: "Donate",
    copy_btn: "Copy",
    btn_refresh: "↻ Refresh",
    theme_to_light: "☀️ Light",
    theme_to_dark: "🌙 Dark",
    card_cpu: "Processor & Model",
    card_ram: "Memory (RAM)",
    card_disk: "SSD Storage",
    card_batt: "Battery Health",
    proc_title: "🔥 Top Resource Processes",
    proc_desc: "Identify apps heating up your Intel CPU or consuming RAM.",
    th_proc: "Process",
    batt_tips_title: "🔋 Battery Recommendations",
    sw_status_title: "🛡️ Software Status",
    btn_check_updates: "Check macOS Updates",
    oclp_title: "🚀 OpenCore Legacy Patcher (OCLP) Assistant",
    oclp_desc: "With OpenCore Legacy Patcher (open-source), you can safely install macOS Sonoma (14) or Sequoia (15) on your discontinued Intel Mac.",
    oclp_steps_title: "Safe Step-by-Step Guide",
    btn_oclp_dl: "Download Official OCLP (GitHub)",
    btn_oclp_docs: "Open Official Dortania Guide",
    cleanup_title: "🧹 Safe Scanner & Cleaner",
    cleanup_desc: "Reclaim SSD space by removing temporary user caches and logs without touching system files.",
    btn_rescan: "↻ Rescan",
    btn_run_cleanup: "Clean Selected Items",
    opt_title: "⚙️ Intel Mac Optimizations",
    opt_desc: "Safe user-level tweaks to reduce integrated Intel GPU load and make your Mac feel snappier.",
    quick_maint: "Quick Maintenance",
    btn_flush_dns: "🌐 Flush DNS Cache",
    startup_title: "🚦 User Startup Agents (LaunchAgents)",
    startup_desc: "Disable background agents that slow down startup and drain battery. Re-enable anytime.",
    tools_title: "🧰 Essential Tools for Intel Macs",
    tools_desc: "Modern, lightweight, actively supported software to keep your Intel Mac secure and productive for years.",
    tabs: {
      dashboard: ["Dashboard", "Real-time health of your Intel MacBook"],
      oclp: ["Upgrade macOS (OCLP)", "Install macOS Sonoma or Sequoia on your Intel Mac"],
      cleanup: ["Safe Cleaner", "Reclaim disk space without risking your system"],
      optimize: ["Intel Optimization", "Tweaks for smoother performance and less heat"],
      startup: ["Startup Apps", "Control which background processes start with your Mac"],
      tools: ["Essential Tools", "Modern, secure software for Intel Macs"],
    },
    copied_paypal: "PayPal email copied: " + PAYPAL_EMAIL,
    opening_paypal: "Opening PayPal to support the project...",
    refreshed: "Data refreshed",
  },
};

let currentLang = localStorage.getItem("intelmac_lang") || "es";
let currentTheme = localStorage.getItem("intelmac_theme") || "dark";
let currentTab = "dashboard";
let oclpData = null;

function t(key) {
  return (I18N[currentLang] && I18N[currentLang][key]) || key;
}

function applyLanguage() {
  document.documentElement.lang = currentLang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const k = el.getAttribute("data-i18n");
    if (I18N[currentLang][k]) el.textContent = I18N[currentLang][k];
  });
  document.getElementById("btn-lang").textContent = currentLang === "es" ? "🌐 EN" : "🌐 ES";
  updateThemeButton();
  updateHeader();
}

function updateThemeButton() {
  document.getElementById("btn-theme").textContent =
    currentTheme === "dark" ? t("theme_to_light") : t("theme_to_dark");
}

function applyTheme() {
  document.documentElement.setAttribute("data-theme", currentTheme);
  updateThemeButton();
  if (window.webkit && window.webkit.messageHandlers && window.webkit.messageHandlers.themeChanged) {
    window.webkit.messageHandlers.themeChanged.postMessage(currentTheme);
  }
}

function updateHeader() {
  const [title, sub] = I18N[currentLang].tabs[currentTab] || ["IntelMac Revive", ""];
  document.getElementById("page-title").textContent = title;
  document.getElementById("page-subtitle").textContent = sub;
}

function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.classList.remove("hidden");
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.add("hidden"), 3500);
}

async function apiGet(url) { return (await fetch(url)).json(); }
async function apiPost(url, body) {
  return (await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  })).json();
}

function switchTab(tabId) {
  currentTab = tabId;
  document.querySelectorAll(".nav-item").forEach((b) => b.classList.toggle("active", b.dataset.tab === tabId));
  document.querySelectorAll(".tab-panel").forEach((p) => p.classList.toggle("active", p.id === `tab-${tabId}`));
  updateHeader();
  if (tabId === "oclp") loadOclp();
  if (tabId === "cleanup") loadCleanup();
  if (tabId === "optimize") loadOptimizations();
  if (tabId === "startup") loadAgents();
  if (tabId === "tools") loadTools();
}

async function loadDashboard() {
  const [ov, batt, procs] = await Promise.all([
    apiGet("/api/overview"),
    apiGet("/api/battery"),
    apiGet("/api/processes"),
  ]);

  document.getElementById("sidebar-model").textContent = ov.model_id;
  document.getElementById("sidebar-os").textContent = `${ov.macos_name} ${ov.macos_version} (${ov.arch})`;
  document.getElementById("dash-model").textContent = ov.model_id;
  document.getElementById("dash-cpu").textContent = `${ov.cpu_brand} (${ov.cpu_cores}C / ${ov.cpu_threads}T)`;

  document.getElementById("dash-ram").textContent = `${ov.mem_used_pct}%`;
  document.getElementById("dash-ram-bar").style.width = `${ov.mem_used_pct}%`;
  document.getElementById("dash-ram-sub").textContent = `${ov.mem_used_human} / ${ov.mem_total_human}`;

  document.getElementById("dash-disk").textContent = `${ov.disk_free_human}`;
  document.getElementById("dash-disk-bar").style.width = `${ov.disk_used_pct}%`;
  document.getElementById("dash-disk-sub").textContent = `${ov.disk_used_human} / ${ov.disk_total_human} (${ov.disk_used_pct}%)`;

  if (batt.present) {
    document.getElementById("dash-batt").textContent = `${batt.charge_pct ?? "—"}% (${batt.status})`;
    const cyc = batt.cycle_count != null ? `${batt.cycle_count} cycles` : "Cycles N/A";
    document.getElementById("dash-batt-sub").textContent = `${cyc} · ${batt.condition}`;
  } else {
    document.getElementById("dash-batt").textContent = "AC Power";
    document.getElementById("dash-batt-sub").textContent = "Battery info unavailable";
  }

  document.getElementById("battery-tips").innerHTML = (batt.tips || []).map((x) => `<li>${x}</li>`).join("");
  document.getElementById("software-badges").innerHTML = `
    <span class="badge ${ov.is_intel ? "ok" : "warn"}">Arch: ${ov.arch}</span>
    <span class="badge ${ov.brew_installed ? "ok" : "warn"}">Homebrew: ${ov.brew_installed ? "OK" : "No"}</span>
    <span class="badge ${ov.oclp_installed ? "ok" : "warn"}">OCLP: ${ov.oclp_installed ? "OK" : "No"}</span>
  `;

  document.getElementById("proc-table-body").innerHTML = (procs.processes || [])
    .map((p) => `<tr><td title="${p.path}">${p.name}</td><td>${p.pid}</td><td>${p.cpu.toFixed(1)}%</td><td>${p.mem.toFixed(1)}%</td></tr>`)
    .join("");
}

async function loadOclp() {
  oclpData = await apiGet("/api/oclp");
  document.getElementById("oclp-checks").innerHTML = oclpData.checks
    .map((c) => `<div class="row-item"><div><strong>${c.ok ? "✅" : "⚠️"} ${c.title}</strong><div class="muted">${c.detail}</div></div></div>`)
    .join("");
  document.getElementById("oclp-notes").innerHTML = oclpData.notes.map((n) => `<p>${n}</p>`).join("");
  document.getElementById("oclp-steps").innerHTML = oclpData.steps.map((s) => `<li>${s}</li>`).join("");
}

async function loadCleanup() {
  const data = await apiGet("/api/cleanup/scan");
  document.getElementById("cleanup-summary").innerHTML = `<strong>${data.total_reclaimable_human}</strong>`;
  document.getElementById("cleanup-list").innerHTML = data.targets
    .map((x) => `
      <label class="row-item" style="cursor:pointer;">
        <div style="display:flex;align-items:center;gap:12px;">
          <input type="checkbox" class="cleanup-cb" value="${x.id}" ${x.id !== "trash" ? "checked" : ""} />
          <div><strong>${x.name}</strong> <span class="badge">${x.risk}</span><div class="muted">${x.description} (${x.file_count})</div></div>
        </div>
        <strong>${x.size_human}</strong>
      </label>`)
    .join("");
}

async function loadOptimizations() {
  const data = await apiGet("/api/optimizations");
  document.getElementById("opt-list").innerHTML = data.optimizations
    .map((o) => `
      <div class="row-item">
        <div><strong>${o.title}</strong><div class="muted">${o.description}</div></div>
        <button class="btn ${o.enabled ? "btn-secondary" : "btn-primary"}" onclick="toggleOpt('${o.id}', ${!o.enabled})">
          ${o.enabled ? (currentLang === "es" ? "Desactivar" : "Disable") : (currentLang === "es" ? "Activar" : "Enable")}
        </button>
      </div>`)
    .join("");
}

window.toggleOpt = async function (id, enable) {
  const res = await apiPost("/api/optimizations/apply", { id, enable });
  showToast(res.message || "OK");
  loadOptimizations();
};

async function loadAgents() {
  const data = await apiGet("/api/launch-agents");
  const listEl = document.getElementById("agents-list");
  if (!data.agents.length) {
    listEl.innerHTML = `<div class="muted">—</div>`;
    return;
  }
  listEl.innerHTML = data.agents
    .map((a) => `
      <div class="row-item">
        <div><strong>${a.label}</strong><div class="muted">${a.program || a.filename}</div></div>
        <button class="btn ${a.enabled ? "btn-secondary" : "btn-primary"}" onclick="toggleAgent('${a.filename}', ${!a.enabled})">
          ${a.enabled ? (currentLang === "es" ? "Deshabilitar" : "Disable") : (currentLang === "es" ? "Habilitar" : "Enable")}
        </button>
      </div>`)
    .join("");
}

window.toggleAgent = async function (filename, enable) {
  const res = await apiPost("/api/launch-agents/toggle", { filename, enable });
  showToast(res.ok ? `${filename}: OK` : `Error: ${res.error}`);
  loadAgents();
};

async function loadTools() {
  const data = await apiGet("/api/tools");
  document.getElementById("tools-container").innerHTML = data.categories
    .map((cat) => `
      <div class="tool-category">
        <h4>${cat.category}</h4>
        <div class="tools-grid">
          ${cat.items.map((item) => `
            <div class="tool-card">
              <div><strong>${item.name}</strong><p class="muted" style="margin-top:4px;">${item.desc}</p></div>
              <div class="code-pill">${item.brew}</div>
              <div><button class="btn btn-primary" onclick="openExternal('${item.url}')">${currentLang === "es" ? "Sitio oficial" : "Official site"}</button></div>
            </div>`).join("")}
        </div>
      </div>`)
    .join("");
}

window.openExternal = async function (url) {
  await apiPost("/api/open-url", { url });
};

document.querySelectorAll(".nav-item").forEach((btn) => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));
document.getElementById("btn-refresh").addEventListener("click", () => { loadDashboard(); showToast(t("refreshed")); });
document.getElementById("btn-rescan").addEventListener("click", loadCleanup);

document.getElementById("btn-lang").addEventListener("click", () => {
  currentLang = currentLang === "es" ? "en" : "es";
  localStorage.setItem("intelmac_lang", currentLang);
  applyLanguage();
});

document.getElementById("btn-theme").addEventListener("click", () => {
  currentTheme = currentTheme === "dark" ? "light" : "dark";
  localStorage.setItem("intelmac_theme", currentTheme);
  applyTheme();
});

document.getElementById("btn-donate").addEventListener("click", async () => {
  await openExternal(PAYPAL_URL);
  showToast(t("opening_paypal"));
});

document.getElementById("btn-copy-paypal").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(PAYPAL_EMAIL);
    showToast(t("copied_paypal"));
  } catch {
    showToast(PAYPAL_EMAIL);
  }
});

document.getElementById("btn-run-cleanup").addEventListener("click", async () => {
  const targets = Array.from(document.querySelectorAll(".cleanup-cb:checked")).map((c) => c.value);
  if (!targets.length) return;
  const res = await apiPost("/api/cleanup/run", { targets });
  showToast(`${res.freed_human} (${res.removed_items})`);
  loadCleanup();
  loadDashboard();
});

document.getElementById("btn-flush-dns").addEventListener("click", async () => {
  const res = await apiPost("/api/optimizations/apply", { id: "flush_dns", enable: true });
  showToast(res.message);
});

document.getElementById("btn-check-updates").addEventListener("click", async () => {
  const out = document.getElementById("update-output");
  out.classList.remove("hidden");
  out.textContent = "softwareupdate -l ...";
  const res = await apiPost("/api/optimizations/apply", { id: "check_updates", enable: true });
  out.textContent = res.message;
});

document.getElementById("btn-open-oclp-releases").addEventListener("click", () => oclpData && openExternal(oclpData.releases_url));
document.getElementById("btn-open-oclp-docs").addEventListener("click", () => oclpData && openExternal(oclpData.official_url));

applyTheme();
applyLanguage();
loadDashboard();
