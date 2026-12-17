import Cocoa
import WebKit

class AppDelegate: NSObject, NSApplicationDelegate, NSWindowDelegate, WKScriptMessageHandler {
    var window: NSWindow!
    var webView: WKWebView!
    var visualEffect: NSVisualEffectView!
    var serverProcess: Process?
    let port = 8765

    func userContentController(_ userContentController: WKUserContentController, didReceive message: WKScriptMessage) {
        if message.name == "themeChanged", let theme = message.body as? String {
            DispatchQueue.main.async {
                if theme == "light" {
                    self.window.appearance = NSAppearance(named: .aqua)
                    self.visualEffect.material = .windowBackground
                } else {
                    self.window.appearance = NSAppearance(named: .darkAqua)
                    self.visualEffect.material = .hudWindow
                }
            }
        }
    }

    func applicationDidFinishLaunching(_ notification: Notification) {
        setupMainMenu()
        startLocalServer()
        setupWindow()
        loadAppWhenReady(attempts: 25)
    }

    func applicationWillTerminate(_ notification: Notification) {
        if let proc = serverProcess, proc.isRunning {
            proc.terminate()
        }
    }

    func applicationShouldTerminateAfterLastWindowClosed(_ sender: NSApplication) -> Bool {
        return true
    }

    private func setupMainMenu() {
        let mainMenu = NSMenu()

        // App Menu
        let appMenuItem = NSMenuItem()
        mainMenu.addItem(appMenuItem)
        let appMenu = NSMenu()
        appMenu.addItem(withTitle: "Acerca de IntelMac Revive", action: #selector(NSApplication.orderFrontStandardAboutPanel(_:)), keyEquivalent: "")
        appMenu.addItem(NSMenuItem.separator())
        appMenu.addItem(withTitle: "Ocultar IntelMac Revive", action: #selector(NSApplication.hide(_:)), keyEquivalent: "h")
        appMenu.addItem(NSMenuItem.separator())
        appMenu.addItem(withTitle: "Salir de IntelMac Revive", action: #selector(NSApplication.terminate(_:)), keyEquivalent: "q")
        appMenuItem.submenu = appMenu

        // View Menu
        let viewMenuItem = NSMenuItem()
        mainMenu.addItem(viewMenuItem)
        let viewMenu = NSMenu(title: "Ver")
        let reloadItem = NSMenuItem(title: "Recargar panel", action: #selector(reloadWebView), keyEquivalent: "r")
        reloadItem.target = self
        viewMenu.addItem(reloadItem)
        viewMenuItem.submenu = viewMenu

        // Window Menu
        let winMenuItem = NSMenuItem()
        mainMenu.addItem(winMenuItem)
        let winMenu = NSMenu(title: "Ventana")
        winMenu.addItem(withTitle: "Minimizar", action: #selector(NSWindow.performMiniaturize(_:)), keyEquivalent: "m")
        winMenu.addItem(withTitle: "Cerrar", action: #selector(NSWindow.performClose(_:)), keyEquivalent: "w")
        winMenuItem.submenu = winMenu

        NSApp.mainMenu = mainMenu
    }

    @objc private func reloadWebView() {
        webView?.reload()
    }

    private func startLocalServer() {
        let resourcePath = Bundle.main.resourcePath ?? FileManager.default.currentDirectoryPath
        let serverScript = (resourcePath as NSString).appendingPathComponent("server.py")

        guard FileManager.default.fileExists(atPath: serverScript) else {
            return
        }

        let proc = Process()
        proc.executableURL = URL(fileURLWithPath: "/usr/bin/python3")
        proc.arguments = [serverScript, "--no-browser"]
        var env = ProcessInfo.processInfo.environment
        env["INTELMAC_PORT"] = "\(port)"
        proc.environment = env

        let pipe = Pipe()
        proc.standardOutput = pipe
        proc.standardError = pipe

        do {
            try proc.run()
            self.serverProcess = proc
        } catch {
            NSLog("Failed to launch local server: \(error)")
        }
    }

    private func setupWindow() {
        let rect = NSRect(x: 0, y: 0, width: 1180, height: 760)
        window = NSWindow(
            contentRect: rect,
            styleMask: [.titled, .closable, .miniaturizable, .resizable, .fullSizeContentView],
            backing: .buffered,
            defer: false
        )
        window.title = "IntelMac Revive"
        window.titleVisibility = .hidden
        window.titlebarAppearsTransparent = true
        window.isMovableByWindowBackground = true
        window.minSize = NSSize(width: 920, height: 620)
        window.backgroundColor = NSColor.clear
        window.isOpaque = false
        window.appearance = NSAppearance(named: .darkAqua)
        window.center()
        window.delegate = self

        // Native macOS vibrancy container
        visualEffect = NSVisualEffectView(frame: rect)
        visualEffect.autoresizingMask = [.width, .height]
        visualEffect.blendingMode = .behindWindow
        visualEffect.material = .hudWindow
        visualEffect.state = .active

        // WKWebView with transparent background to reveal native macOS vibrancy
        let config = WKWebViewConfiguration()
        config.userContentController.add(self, name: "themeChanged")
        config.preferences.setValue(true, forKey: "developerExtrasEnabled")
        webView = WKWebView(frame: rect, configuration: config)
        webView.autoresizingMask = [.width, .height]
        webView.setValue(false, forKey: "drawsBackground")

        visualEffect.addSubview(webView)
        window.contentView = visualEffect
        window.makeKeyAndOrderFront(nil)
        NSApp.activate(ignoringOtherApps: true)
    }

    private func loadAppWhenReady(attempts: Int) {
        guard let url = URL(string: "http://127.0.0.1:\(port)/api/overview") else { return }
        var req = URLRequest(url: url)
        req.timeoutInterval = 0.4

        URLSession.shared.dataTask(with: req) { [weak self] _, response, _ in
            guard let self = self else { return }
            if let http = response as? HTTPURLResponse, http.statusCode == 200 {
                DispatchQueue.main.async {
                    if let appURL = URL(string: "http://127.0.0.1:\(self.port)/") {
                        self.webView.load(URLRequest(url: appURL))
                    }
                }
            } else if attempts > 0 {
                DispatchQueue.main.asyncAfter(deadline: .now() + 0.2) {
                    self.loadAppWhenReady(attempts: attempts - 1)
                }
            } else {
                DispatchQueue.main.async {
                    if let appURL = URL(string: "http://127.0.0.1:\(self.port)/") {
                        self.webView.load(URLRequest(url: appURL))
                    }
                }
            }
        }.resume()
    }
}

let app = NSApplication.shared
app.setActivationPolicy(.regular)
let delegate = AppDelegate()
app.delegate = delegate
app.run()
