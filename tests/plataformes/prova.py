#!/usr/bin/env python3
"""Prova manual de la versió publicada de 9xADN. Només dades sintètiques."""
import base64, hashlib, json, os, platform, queue, re, shutil, signal
import socket, stat, struct, subprocess, sys, tempfile, threading, time
import traceback, urllib.error, urllib.request
from pathlib import Path

TAG = os.environ.get("PROVA_TAG", "xen-node-v0.06.4").strip() or "xen-node-v0.06.4"
assert re.fullmatch(r"xen-node-v[0-9]+\.[0-9]{2}\.[0-9]+(-rc[0-9]+)?", TAG), TAG
VERSION = TAG[len("xen-node-v"):].split("-rc")[0]
BASE_URL = f"https://github.com/qtorb/9xadn-web/releases/download/{TAG}/"
WIN_SHA = "5a7f031d97f9273df702ccff56528e507dab1ff81431511ad26913c4c30aefbe"
MAC = sys.platform == "darwin"
WIN = sys.platform == "win32"
OUT = Path(os.environ.get("PROVA_OUT", "resultats")).resolve()
OUT.mkdir(parents=True, exist_ok=True)
TMP = Path(tempfile.mkdtemp(prefix="9xadn-prova-", dir=os.environ.get("RUNNER_TEMP") or None)).resolve()
DL = TMP / "descargues"
DL.mkdir()
ORIGINAL_HOME = Path.home()
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
RESULTS, INFO, HIDDEN = [], {}, set()
PROCS, NODES = [], []

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.stderr.reconfigure(encoding="utf-8", errors="replace")

def redact(s):
    s = str(s)
    for h in sorted(HIDDEN, key=len, reverse=True):
        if h:
            s = s.replace(h, "[ocult]")
    return s

def save():
    data = {"system": platform.platform(), "architecture": platform.machine(),
            "runner": os.environ.get("PROVA_RUNNER", "local"), "release": TAG,
            "results": RESULTS, "info": INFO}
    (OUT / "resultats.json").write_text(redact(json.dumps(data, ensure_ascii=False, indent=2)), encoding="utf-8")
    lines = ["| Comprovació | Resultat | Detall |", "|---|---|---|"]
    for r in RESULTS:
        d = r["detail"].replace("|", "/").replace("\n", " ")
        lines.append(f'| {r["name"]} | {r["status"]} | {d[:500]} |')
    (OUT / "resultats.md").write_text(redact("\n".join(lines) + "\n"), encoding="utf-8")

def check(name, fn):
    try:
        detail = fn()
        ok = True
    except Exception as e:
        ok = False
        detail = f"{type(e).__name__}: {e}"
        with open(OUT / "errors.log", "a", encoding="utf-8") as f:
            f.write(redact(f"--- {name}\n{traceback.format_exc()}\n"))
    if detail is None:
        detail = ""
    if not isinstance(detail, str):
        detail = json.dumps(detail, ensure_ascii=False)
    detail = redact(detail)
    RESULTS.append({"name": name, "status": "OK" if ok else "FAIL", "detail": detail})
    print(f'[{"OK" if ok else "FAIL"}] {name}: {detail}', flush=True)
    save()
    return ok

def cmd(args, timeout=30, env=None, cwd=None):
    try:
        p = subprocess.run([str(a) for a in args], capture_output=True, timeout=timeout,
                           env=env, cwd=cwd, creationflags=(subprocess.CREATE_NO_WINDOW if WIN else 0))
        return {"exit": p.returncode,
                "output": (p.stdout + p.stderr).decode("utf-8", errors="replace").strip()}
    except subprocess.TimeoutExpired:
        return {"exit": "timeout", "output": f"No ha acabat en {timeout} s"}
    except OSError as e:
        return {"exit": "error", "output": str(e)}

def ps(script, timeout=40):
    return cmd(["powershell", "-NoProfile", "-NonInteractive", "-Command",
                "[Console]::OutputEncoding=[Text.Encoding]::UTF8; " + script], timeout=timeout)

def psq(s):
    return "'" + str(s).replace("'", "''") + "'"

def raw(n, path, body=None, origin=None):
    url = n["url"] + path if isinstance(n, dict) else n.rstrip("/") + path
    base = n["url"] if isinstance(n, dict) else n.rstrip("/")
    port = urllib.parse.urlsplit(url).port if hasattr(urllib, "parse") else __import__("urllib.parse", fromlist=["x"]).urlsplit(url).port
    assert port != 18787
    data = json.dumps(body).encode() if body is not None else None
    headers = {}
    if data is not None:
        headers = {"Content-Type": "application/json", "Origin": origin or base}
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data is not None else "GET")
    try:
        with OPENER.open(req, timeout=15) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()

def api(n, path, body=None):
    code, data = raw(n, path, body)
    assert 200 <= code < 300, f"{path}: HTTP {code}: {data[:400].decode('utf-8','replace')}"
    j = json.loads(data) if data else None
    if path.startswith("/api/replica") and isinstance(j, dict):
        hide_replica(j)
    return j

def hide_replica(v):
    if v.get("parell"):
        HIDDEN.add(v["parell"])
        HIDDEN.update(x for x in v["parell"].split() if len(x) > 20)
    for k in ("clau_publica", "clau_x25519"):
        if v.get(k):
            HIDDEN.add(v[k])

def make_node(name):
    home = TMP / ("home-" + name)
    home.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("XEN_")}
    env.update(HOME=str(home), DO_NOT_TRACK="1")
    if WIN:
        local, roaming = home / "AppData" / "Local", home / "AppData" / "Roaming"
        local.mkdir(parents=True, exist_ok=True)
        roaming.mkdir(parents=True, exist_ok=True)
        env.update(USERPROFILE=str(home), LOCALAPPDATA=str(local), APPDATA=str(roaming))
        data = local / "9xADN"
    elif MAC:
        data = home / "Library" / "Application Support" / "9xADN"
    else:
        data = home / ".local" / "share" / "9xadn"
    n = {"name": name, "home": home, "env": env, "data": data,
         "casa": data / "casa", "bustia": data / "bustia", "url": None}
    NODES.append(n)
    return n

def wait_panel(n, seconds=30, proc=None):
    end = time.time() + seconds
    f = n["data"] / "panell.url"
    while time.time() < end:
        if f.exists():
            u = f.read_text(encoding="utf-8").strip().rstrip("/")
            m = re.fullmatch(r"http://127\.0\.0\.1:(\d+)", u)
            if m and int(m.group(1)) != 18787:
                try:
                    st = api(u, "/api/estat")
                    n["url"] = u
                    return st
                except Exception:
                    pass
        if proc is not None and proc.poll() is not None:
            break
        time.sleep(.3)
    raise RuntimeError(f'El panell {n["name"]} no ha arrencat')

def mac_pids():
    out = cmd(["ps", "-axww", "-o", "pid=,command="])["output"]
    found = []
    for line in out.splitlines():
        parts = line.strip().split(None, 1)
        if len(parts) == 2 and parts[0].isdigit() and parts[1].startswith(str(TMP) + "/"):
            found.append(int(parts[0]))
    return found

def stop(p):
    if p is not None and p.poll() is None:
        p.terminate()
        try:
            p.wait(6)
        except subprocess.TimeoutExpired:
            p.kill()
            p.wait(6)

def stop_all_primary():
    for p in list(PROCS):
        stop(p)
    PROCS.clear()
    if MAC:
        for pid in mac_pids():
            try:
                os.kill(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass
        time.sleep(1)
        for pid in mac_pids():
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
    time.sleep(.5)

def launch(n, binary, args=(), browser=False):
    env = dict(n["env"])
    if not browser:
        env["XEN_NODE_SENSE_NAVEGADOR"] = "1"
    log = TMP / f'app-{n["name"]}.log'
    with open(log, "ab") as f:
        p = subprocess.Popen([str(binary), *map(str, args)], env=env, cwd=str(n["home"]),
                             stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT)
    PROCS.append(p)
    n["proc"] = p
    return p

def desktop(name):
    target = OUT / (name + ".png")
    if MAC:
        return cmd(["screencapture", "-x", target], timeout=15)
    if WIN:
        return ps("Add-Type -AssemblyName System.Windows.Forms,System.Drawing; "
                  "$b=[System.Windows.Forms.Screen]::PrimaryScreen.Bounds; "
                  "$m=New-Object System.Drawing.Bitmap $b.Width,$b.Height; "
                  "$g=[System.Drawing.Graphics]::FromImage($m); "
                  "$g.CopyFromScreen($b.Location,[System.Drawing.Point]::Empty,$b.Size); "
                  f"$m.Save({psq(target)},[System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $m.Dispose()")
    return None

def verify_panel(n):
    st = api(n, "/api/estat")
    port = int(n["url"].rsplit(":", 1)[1])
    assert 18790 <= port <= 18809, n["url"]
    curl = "curl.exe" if WIN else "curl"
    c = cmd([curl, "--noproxy", "*", "-sS", "-o", os.devnull, "-w", "%{http_code}", n["url"] + "/"])
    assert c["output"] == "200", c
    assert st.get("versio") == VERSION, st.get("versio")
    return f'{n["url"]} · GET / HTTP 200 · versió {st["versio"]}'

def download():
    curl = "curl.exe" if WIN else "curl"
    ua = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
          if WIN else "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15")
    def get(name):
        failures = []
        for attempt in range(6):
            c = cmd([curl, "-fL", "--retry", "3", "--retry-all-errors", "--retry-delay", "2",
                     "--connect-timeout", "20", "--max-time", "120", "-sS", "-A", ua,
                     "-o", DL / name, BASE_URL + name], timeout=400)
            if c["exit"] == 0:
                if failures:
                    INFO.setdefault("download_retries", {})[name] = failures
                return
            failures.append(c)
            time.sleep(min(5 * (attempt + 1), 20))
        raise AssertionError((name, failures))
    get("SHA256SUMS.txt")
    shutil.copy(DL / "SHA256SUMS.txt", OUT / "SHA256SUMS.txt")
    sums = {}
    for line in (DL / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.strip().lstrip("*")
        assert re.fullmatch(r"[0-9a-fA-F]{64}", h) and Path(name).name == name, line
        sums[name] = h.lower()
    required = ["9xADN-macos-apple-silicon.zip", "9xADN-macos-intel.zip",
                "xen-node-darwin-arm64", "xen-node-darwin-amd64", "xen-node-windows-amd64.exe"]
    assert all(x in sums for x in required), list(sums)
    verified = {}
    for name, expected in sums.items():
        get(name)
        actual = hashlib.sha256((DL / name).read_bytes()).hexdigest()
        assert actual == expected, f"SHA-256 incorrecte: {name}: {actual} != {expected}"
        verified[name] = actual
    if TAG == "xen-node-v0.06.4":
        assert verified["xen-node-windows-amd64.exe"] == WIN_SHA
    INFO["checksums"] = verified
    with open(OUT / "checksums-verificats.txt", "w", encoding="utf-8") as f:
        for name, h in verified.items():
            f.write(f"OK  {h}  {name}\n")
    return f"{len(verified)} fitxers baixats amb curl; totes les sumes SHA-256 coincideixen"

def quarantine(path):
    value = f"0081;{int(time.time()):x};Safari;"
    for p in ([path] if path.is_file() else [path, *path.rglob("*")]):
        c = cmd(["xattr", "-w", "com.apple.quarantine", value, p])
        assert c["exit"] == 0, c

def key_files(n):
    files, keys = [], []
    for root, dirs, fs in os.walk(n["data"]):
        for fn in fs:
            p = Path(root) / fn
            mode = stat.S_IMODE(p.lstat().st_mode)
            item = {"file": str(p.relative_to(n["data"])), "mode": oct(mode)}
            files.append(item)
            if fn.endswith((".clau", ".key", ".token")) or "private" in fn.lower():
                keys.append(item)
    INFO.setdefault("data_files", {})[n["name"]] = files
    return files, keys

def check_data(n):
    api(n, "/api/replica")  # genera les claus de rèplica
    assert n["casa"].is_dir() and n["bustia"].is_dir(), str(n["data"])
    files, keys = key_files(n)
    present = {Path(k["file"]).name for k in keys}
    assert {"ed25519.clau", "x25519.clau", "replica-ed25519.clau", "replica-x25519.clau"} <= present, keys
    if WIN:
        acl = {}
        acl["data"] = cmd(["icacls", n["data"]])
        for k in keys:
            acl[k["file"]] = cmd(["icacls", n["data"] / k["file"]])
        INFO.setdefault("windows_acl", {})[n["name"]] = acl
        bad = [k for k, v in acl.items() if v["exit"] != 0]
        assert not bad, acl
        broad = []
        for k, v in acl.items():
            if re.search(r"(Everyone|BUILTIN\\Users|Authenticated Users|Todos):", v["output"], re.I):
                broad.append(k)
        assert not broad, f"Permisos amplis a {broad}: {acl}"
        return f'%LOCALAPPDATA%\\9xADN · {len(keys)} fitxers de claus/tokens; ACL sense accés general (Windows no usa 0600)'
    bad = [k for k in keys if k["mode"] != "0o600"]
    assert not bad, bad
    dm = stat.S_IMODE(n["data"].stat().st_mode)
    assert dm == 0o700, oct(dm)
    where = "~/Library/Application Support/9xADN" if MAC else "~/.local/share/9xadn"
    return f"{where} (0700) · claus en 0600: " + ", ".join(sorted(present))

def extract_icon(app):
    data = (app / "Contents" / "Resources" / "AppIcon.icns").read_bytes()
    assert data[:4] == b"icns"
    images = []
    i = 8
    while i + 8 <= len(data):
        size = struct.unpack(">I", data[i + 4:i + 8])[0]
        assert size >= 8
        chunk = data[i + 8:i + size]
        if chunk.startswith(b"\x89PNG\r\n\x1a\n"):
            images.append((struct.unpack(">I", chunk[16:20])[0], chunk))
        i += size
    assert images, "AppIcon.icns no conté cap PNG"
    width, chunk = max(images, key=lambda x: x[0])
    target = OUT / "00-icona-AppIcon.png"
    target.write_bytes(chunk)
    from PIL import Image
    im = Image.open(target).convert("RGBA")
    pixels = list(im.getdata())
    turquoise = sum(1 for r, g, b, a in pixels if a > 200 and abs(r) < 55 and abs(g - 163) < 45 and abs(b - 154) < 45)
    white = sum(1 for r, g, b, a in pixels if a > 200 and min(r, g, b) > 225)
    INFO["icon"] = {"width": width, "turquoise_pixels": turquoise, "white_pixels": white,
                    "sha256": hashlib.sha256(chunk).hexdigest()}
    assert turquoise > len(pixels) * .01 and white > len(pixels) * .1, INFO["icon"]
    return INFO["icon"]

def mac_open(n, app, browser=True):
    # LaunchServices no hereta necessàriament l'entorn del terminal.
    vals = {"HOME": str(n["home"]), "DO_NOT_TRACK": "1"}
    if not browser:
        vals["XEN_NODE_SENSE_NAVEGADOR"] = "1"
    for k, v in vals.items():
        c = cmd(["launchctl", "setenv", k, v])
        assert c["exit"] == 0, c
    # Ordre exacta que faria servir una persona des del Terminal.
    return cmd(["open", "9xADN.app"], timeout=20, cwd=str(app.parent), env=n["env"])

def reset_launchctl():
    if MAC:
        for k in ("HOME", "DO_NOT_TRACK", "XEN_NODE_SENSE_NAVEGADOR"):
            cmd(["launchctl", "unsetenv", k])

def mcp_test(n, binary, label):
    st = api(n, "/api/estat")
    conn = st.get("connexio_mcp") or {}
    args = ["mcp", "--casa", str(n["casa"]), "--bustia", str(n["bustia"])]
    advertised = conn.get("arguments") or []
    assert len(advertised) == 5 and advertised[0] == "mcp" and advertised[1] == "--casa" and advertised[3] == "--bustia", advertised
    assert os.path.normcase(os.path.realpath(advertised[2])) == os.path.normcase(os.path.realpath(args[2])), advertised
    assert os.path.normcase(os.path.realpath(advertised[4])) == os.path.normcase(os.path.realpath(args[4])), advertised
    errpath = TMP / f"mcp-{label}.stderr"
    out = {}
    with open(errpath, "wb") as err:
        p = subprocess.Popen([str(binary), *args], env=n["env"], cwd=str(n["home"]),
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err)
        q = queue.Queue()
        def reader():
            for line in iter(p.stdout.readline, b""):
                q.put(line)
            q.put(None)
        threading.Thread(target=reader, daemon=True).start()
        def send(obj):
            p.stdin.write((json.dumps(obj) + "\n").encode())
            p.stdin.flush()
        def call(i, method, params=None):
            msg = {"jsonrpc": "2.0", "id": i, "method": method}
            if params is not None:
                msg["params"] = params
            send(msg)
            end = time.time() + 20
            while time.time() < end:
                try:
                    line = q.get(timeout=max(.1, end - time.time()))
                except queue.Empty:
                    break
                if line is None:
                    break
                j = json.loads(line.decode("utf-8"))
                if j.get("id") == i:
                    assert "error" not in j, j
                    return j["result"]
            err.flush()
            raise RuntimeError(f"MCP sense resposta a {method}; stderr: {errpath.read_text(errors='replace')[-1000:]}")
        try:
            out["initialize"] = call(1, "initialize", {
                "protocolVersion": "2024-11-05", "capabilities": {},
                "clientInfo": {"name": "claude-desktop", "version": "1.0"}})
            send({"jsonrpc": "2.0", "method": "notifications/initialized"})
            tools = call(2, "tools/list", {})["tools"]
            prompts = call(3, "prompts/list", {})["prompts"]
            read = call(4, "tools/call", {"name": "9x_memoria_llegeix", "arguments": {"organisme": "multi-llm-context"}})
            out.update(tools=[t["name"] for t in tools], prompts=[x["name"] for x in prompts],
                       read={"isError": read.get("isError", False), "content_items": len(read.get("content", [])),
                             "contains_initial_rule": "Ask before" in json.dumps(read) or bool(read.get("content"))})
            INFO.setdefault("mcp", {})[label] = out
            assert len(tools) == 8, out
            assert len(prompts) == 1, out
            assert not read.get("isError") and read.get("content"), read
        finally:
            try:
                p.stdin.close()
                p.wait(4)
            except Exception:
                stop(p)
            try:
                p.stdout.close()
            except Exception:
                pass
    return f'{len(tools)} eines, {len(prompts)} prompt; lectura 9x_memoria_llegeix correcta'

def mcp_sense_args(binary, env, home, crides, label):
    errpath = TMP / f"mcp-sense-args-{label}.stderr"
    out = []
    with open(errpath, "wb") as err:
        p = subprocess.Popen([str(binary), "mcp"], env=env, cwd=str(home),
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err)
        q = queue.Queue()
        def reader():
            for line in iter(p.stdout.readline, b""):
                q.put(line)
            q.put(None)
        threading.Thread(target=reader, daemon=True).start()
        def call(i, method, params=None):
            msg = {"jsonrpc": "2.0", "id": i, "method": method}
            if params is not None:
                msg["params"] = params
            p.stdin.write((json.dumps(msg) + "\n").encode())
            p.stdin.flush()
            end = time.time() + 20
            while time.time() < end:
                try:
                    line = q.get(timeout=max(.1, end - time.time()))
                except queue.Empty:
                    break
                if line is None:
                    break
                j = json.loads(line.decode("utf-8"))
                if j.get("id") == i:
                    return j
            err.flush()
            raise RuntimeError(f"MCP sense resposta a {method}; stderr: {errpath.read_text(errors='replace')[-1000:]}")
        try:
            out.append(call(1, "initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                              "clientInfo": {"name": "claude-desktop", "version": "1.0"}}))
            p.stdin.write(b'{"jsonrpc":"2.0","method":"notifications/initialized"}\n')
            p.stdin.flush()
            i = 2
            for name, args in crides:
                out.append(call(i, "tools/call", {"name": name, "arguments": args}))
                i += 1
        finally:
            try:
                p.stdin.close()
                p.wait(6)
            except Exception:
                stop(p)
    return out, p.returncode

def proves_v0066(browser, n, binary):
    """v0.06.6: etiqueta de la carpeta de réplica, propostes només al seu organisme,
    subtítols i imatges propis de les dues defenses, text de 10 esdeveniments,
    MCP sense arguments i, a Windows, ACL privada en una carpeta personalitzada."""
    pg = new_page(browser)
    try:
        open_replica(pg, n)
        lab = pg.locator("label[for='e-rpl']")
        assert lab.count() == 1 and lab.first.is_visible(), "sense etiqueta visible"
        assert lab.first.inner_text().strip() == "Carpeta de sincronización", lab.first.inner_text()
        shot(pg, "20-v0066-replica-etiqueta", full=True)
    finally:
        pg.context.close()
    return "Etiqueta «Carpeta de sincronización» visible"

def proves_v0066_plantilles(browser, n):
    pg = new_page(browser)
    try:
        go(pg, n, "/?lang=es")
        pg.locator("button.org-nou").first.click()
        pg.wait_for_selector("button.tria-o.org-card")
        pg.wait_for_timeout(800)
        cards = pg.evaluate("""() => [...document.querySelectorAll('button.tria-o.org-card')].map(c => ({
            nom: (c.querySelector('b')||{}).textContent || '', img: (c.querySelector('img')||{}).getAttribute ? c.querySelector('img').getAttribute('src') : '',
            w: c.querySelector('img') ? c.querySelector('img').naturalWidth : 0,
            sub: (c.querySelector('.org-start')||{}).textContent || ''}))""")
        INFO["v0066_plantilles"] = cards
        ci = next((c for c in cards if c["nom"].strip() == "Defensa integral"), None)
        cd = next((c for c in cards if c["nom"].strip().startswith("Defensa digital")), None)
        assert ci and cd, cards
        assert ci["img"] != cd["img"] and "digital-defense-explorer" in cd["img"] and cd["w"] > 0, (ci, cd)
        assert ci["sub"].strip() == "Empieza desde las apps de IA, los puertos y las conexiones de este ordenador", ci
        assert cd["sub"].strip() == "Empieza desde el Wi-Fi de este ordenador y un sitio que elijas", cd
        shot(pg, "21-v0066-plantilles", full=True)
    finally:
        pg.context.close()
    return "Defensa integral i Defensa digital amb imatge i subtítol propis"

def proves_v0066_proposta(browser, n, binary):
    seo = api(n, "/api/organismes", {"plantilla_id": "seo-technical-guardian", "idioma": "es"})["id"]
    res, code = mcp_sense_args(binary, n["env"], n["home"], [("9x_accio_proposa", {
        "agent": "claude", "accio": "canvia", "resum": "Proposta de prova per a la memoria compartida",
        "organisme": "multi-llm-context"})], "proposta")
    assert "error" not in res[0] and res[0]["result"]["serverInfo"]["version"] == VERSION, res[0]
    assert "error" not in res[1] and not res[1]["result"].get("isError"), res[1]
    pg = new_page(browser)
    try:
        api(n, "/api/organismes/actiu", {"id": seo})
        go(pg, n, "/?lang=es")
        pg.wait_for_selector(".barra")
        txt = pg.locator("body").inner_text()
        assert "SEO" in txt, txt[:800]
        assert "Proposta de prova per a la memoria compartida" not in txt and pg.locator("[data-a=detallp]").count() == 0, txt[:1500]
        shot(pg, "22-v0066-seo-inici-sense-proposta", full=True)
        api(n, "/api/organismes/actiu", {"id": "multi-llm-context"})
        go(pg, n, "/?lang=es")
        pg.wait_for_selector(".barra")
        txt = pg.locator("body").inner_text()
        assert "Proposta de prova per a la memoria compartida" in txt, txt[:1500]
        d = pg.locator("[data-a=detallp]").first
        fs = d.evaluate("e => getComputedStyle(e).fontSize")
        assert d.inner_text().strip() == "Ver detalle" and fs == "13px", fs
        shot(pg, "23-v0066-memoria-proposta-detall", full=True)
    finally:
        pg.context.close()
    return "La proposta de memòria compartida surt al seu inici i no al del guardià SEO; «Ver detalle» a 13px"

def proves_v0066_tecnic(browser, n):
    pg = new_page(browser)
    try:
        pg.goto(n["url"].rstrip("/") + "/tecnic", wait_until="domcontentloaded")
        pg.wait_for_timeout(1200)
        txt = pg.locator("#telemetria-text").text_content() or ""
        assert "10" in txt and "5 eventos" not in txt and "5 esdeveniments" not in txt and "5 basic" not in txt, txt
        shot(pg, "24-v0066-panell-tecnic", full=True)
    finally:
        pg.context.close()
    return "Panell tècnic: " + " ".join(txt.split())

def proves_v0066_mcp(binary):
    m = make_node("mcp-sense-args")
    res, code = mcp_sense_args(binary, m["env"], m["home"], [("tools-placeholder", {})][:0] + [("9x_estat", {})], "defecte")
    assert "error" not in res[0] and res[0]["result"]["serverInfo"]["version"] == VERSION, res[0]
    assert code == 0, code
    assert (m["casa"] / "node.json").exists() or any(m["casa"].iterdir()), list(m["data"].iterdir())
    assert m["bustia"].is_dir(), str(m["bustia"])
    return f"«mcp» sense arguments respon a initialize ({res[0]['result']['serverInfo']['version']}) i prepara {m['data'].name}/casa i bustia"

def proves_v0066_acl(binary):
    if not WIN:
        return "Només Windows"
    m = make_node("acl")
    compartida = m["home"] / "compartida"
    compartida.mkdir()
    r = cmd(["icacls", str(compartida), "/grant", "*S-1-1-0:(OI)(CI)F"])
    assert r["exit"] == 0, r
    dades = compartida / "9xADN"
    env = dict(m["env"], XEN_NODE_DADES=str(dades))
    res, code = mcp_sense_args(binary, env, m["home"], [("9x_estat", {})], "acl")
    assert "error" not in res[0], res[0]
    api_files = []
    for root, dirs, fs in os.walk(dades):
        api_files.append(Path(root))
        api_files += [Path(root) / f for f in fs]
    dolents = {}
    informe = {}
    for f in api_files:
        a = ps(f"$a=Get-Acl -LiteralPath {psq(f)}; [pscustomobject]@{{Protegit=$a.AreAccessRulesProtected; Regles=@($a.Access | ForEach-Object {{ $_.IdentityReference.Value + '|' + $_.AccessControlType + '|' + $_.IsInherited }}); Usuari=[System.Security.Principal.WindowsIdentity]::GetCurrent().Name}} | ConvertTo-Json -Compress")
        informe[str(f.relative_to(compartida))] = a["output"].strip()
        try:
            j = json.loads(a["output"])
        except Exception:
            dolents[str(f)] = a
            continue
        regles = j.get("Regles") or []
        if isinstance(regles, str):
            regles = [regles]
        usuari = str(j.get("Usuari", "")).lower()
        if not regles or not all(x.lower().startswith(usuari + "|allow") for x in regles):
            dolents[str(f.relative_to(compartida))] = j
    INFO["v0066_acl"] = informe
    assert api_files and not dolents, dolents
    return f"{len(api_files)} carpetes i fitxers de la carpeta de dades personalitzada amb accés només per a l'usuari actual"

def proves_v0067_windows_benvinguda(browser, n):
    """v0.06.7: Windows ofereix instal·lar l'app; les proves continuen sense instal·lar."""
    pg = new_page(browser)
    try:
        w = api(n, "/api/windows")
        assert w.get("windows") is True and w.get("mostrar_benvinguda") is True, w
        pg.goto(n["url"] + "/?lang=es", wait_until="domcontentloaded")
        inst = pg.get_by_role("button", name="Instalar 9xADN", exact=True)
        inst.wait_for()
        skip = pg.get_by_role("button", name="Usarlo sin instalar", exact=True)
        skip.wait_for()
        assert pg.locator("#avis-passos").count() == 1
        shot(pg, "00-windows-v0067-benvinguda")
        skip.click()
        pg.wait_for_selector("h1")
        w = api(n, "/api/windows")
        assert w.get("mostrar_benvinguda") is False and w.get("installat") is False, w
        assert org_state(n).get("primera_vegada") is True
    finally:
        pg.context.close()
    return "Windows ofereix instal·lar 9xADN o fer-lo servir sense instal·lar"

def proves_v0067_passos(browser, n):
    """v0.06.7: passos, obrir una petició no l'aprova, i «masia» no és un secret."""
    pg = new_page(browser)
    seen = []
    try:
        go(pg, n, "/?lang=es")
        pg.wait_for_selector(".barra")
        pg.locator("#avis-passos").first.wait_for()
        avis = pg.locator(".avis-estat:visible").first
        avis.wait_for()
        seen.append("Inicio: " + " ".join(avis.inner_text().split())[:200])
        shot(pg, "30-v0067-passos-0", full=True)

        def pendents():
            return [x.get("id") for x in (api(n, "/api/estat").get("aprovacions_pendents") or []) if not x.get("aprovada")]
        before = pendents()
        assert before, "No hi ha cap petició pendent"
        pg.get_by_role("button", name="Revisa la petición", exact=True).click()
        dlg = pg.locator("dialog[open]")
        dlg.wait_for()
        pg.wait_for_timeout(300)
        pg.keyboard.press("Enter")
        pg.keyboard.press("Escape")
        pg.wait_for_timeout(500)
        assert pendents() == before, (before, pendents())

        code, body = raw(n, "/api/memoria", {"accio": "crea", "clau": "La masia", "valor": "La masia necessita una teulada nova abans de la tardor."})
        assert 200 <= code < 300, (code, body[:300])
        secret = "AKIA" + "IOSFODNN7EXAMPLE"
        code2, body2 = raw(n, "/api/memoria", {"accio": "crea", "clau": "Secret de prova", "valor": secret})
        assert not (200 <= code2 < 300), (code2, body2[:300])

        nav(pg, "Memoria")
        pg.get_by_text("La masia necessita una teulada nova abans de la tardor.").first.wait_for()
        pg.locator(".avis-estat:visible").first.wait_for()
        seen.append("Memoria: " + " ".join(pg.locator(".avis-estat:visible").first.inner_text().split())[:200])
        pg.get_by_role("button", name="+ Nueva nota", exact=True).first.click()
        pg.locator("section.form-bloc .pas-bloc").first.wait_for()
        shot(pg, "30-v0067-passos-memoria", full=True)
    finally:
        pg.context.close()
    return " | ".join(seen) + " | obrir la petició no l'aprova; nota amb «masia» desada i secret rebutjat"

def org_state(n):
    d = api(n, "/api/organismes")
    return {"primera_vegada": d.get("primera_vegada"),
            "organismes": [{k: o.get(k) for k in ("id", "nom", "plantilla_origen", "estat")} for o in d.get("organismes", [])]}

def disk_org(n):
    p = n["casa"] / "organismes.json"
    return p.read_bytes() if p.exists() else None

def new_page(browser):
    ctx = browser.new_context(viewport={"width": 1440, "height": 900}, locale="es-ES",
                              extra_http_headers={"Accept-Language": "es-ES,es;q=0.9"})
    pg = ctx.new_page()
    pg.set_default_timeout(15000)
    pg.on("pageerror", lambda e: INFO.setdefault("browser_errors", []).append(str(e)[:500]))
    return pg

def mask(pg):
    pg.evaluate("""codes => {
      const root=document.getElementById('arrel')||document.body;
      const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);
      let t; while(t=w.nextNode()){for(const c of codes){if(t.nodeValue.includes(c))t.nodeValue=t.nodeValue.split(c).join('[ocult]');}}
      for(const e of document.querySelectorAll('input,textarea')){
        for(const c of codes){if(e.value && e.value.includes(c))e.value='[ocult]';}
      }
    }""", sorted(HIDDEN, key=len, reverse=True))

def shot(pg, name, full=False):
    pg.wait_for_timeout(500)
    mask(pg)
    pg.screenshot(path=str(OUT / (name + ".png")), full_page=full, animations="disabled")

def go(pg, n, suffix="/"):
    # Passar per una pàgina buida força una càrrega nova encara que només canviï la query.
    pg.goto("about:blank")
    pg.goto(n["url"] + suffix, wait_until="domcontentloaded")
    if MAC and VERSION >= "0.06.8":
        # v0.06.8: macOS mostra la benvinguda de la icona de l'escriptori; es continua sense instal·lar.
        pg.wait_for_selector("h1, button[data-a='locskip']")
        salta_benvinguda_mac(pg)
    pg.wait_for_selector("h1")
    pg.wait_for_timeout(700)

def salta_benvinguda_mac(pg):
    skip = pg.locator("button[data-a='locskip']")
    if skip.count() and skip.first.is_visible():
        skip.first.click()
        pg.wait_for_timeout(500)

def nav(pg, label):
    pg.get_by_role("button", name=label, exact=True).first.click()
    pg.wait_for_timeout(600)

def boto_desa_replica(pg):
    # v0.06.7 afegeix un botó a l’avís d’estat; es fa servir el del formulari.
    if VERSION >= "0.06.7":
        return pg.locator("form[data-rpl='1'] button", has_text="Guardar la carpeta")
    return pg.get_by_role("button", name="Guardar la carpeta", exact=True)

def open_replica(pg, n):
    go(pg, n, "/?lang=es")
    nav(pg, "Ajustes")
    b = pg.locator("button.set-obrir", has_text="Réplica entre dispositivos").first
    b.click()
    boto_desa_replica(pg).wait_for()
    pg.wait_for_timeout(500)

def ui_tests(browser, n):
    pg = new_page(browser)

    def activation():
        before = org_state(n)
        disk_before = disk_org(n)
        code, body = raw(n, "/?activa=multi-llm-context&lang=es")
        assert code == 200, code
        writes = []
        pg.on("request", lambda r: writes.append(r.url) if r.method == "POST" and "/api/organismes" in r.url else None)
        go(pg, n, "/?activa=multi-llm-context&lang=es")
        if VERSION >= "0.06.7":
            pg.locator("#avis-estat .avis-tit", has_text="¿Crear este organismo?").wait_for()
            assert pg.locator("button[data-a='creara1']").is_visible()
        else:
            pg.get_by_role("heading", name="¿Crear este organismo?").wait_for()
        pg.wait_for_timeout(1000)
        after = org_state(n)
        assert before.get("primera_vegada") is True and after.get("primera_vegada") is True, (before, after)
        assert disk_org(n) == disk_before, "Ha canviat organismes.json abans de confirmar"
        assert not writes, writes
        assert pg.evaluate("document.documentElement.lang") == "es"
        assert "Memoria compartida" in pg.locator("body").inner_text()
        shot(pg, "01-activacion-confirmacion")
        return "HTTP 200; demana confirmació en castellà; no crea res abans de confirmar"
    check("Activació per enllaç", activation)

    def csrf():
        before, disk_before = org_state(n), disk_org(n)
        resets = 0
        for attempt in range(3):
            try:
                code, _ = raw(n, "/api/organismes", {"nom": "PRUEBA_ORIGEN_EXTERNO", "missio": "No debe crearse"},
                              origin="https://example.org")
                break
            except (ConnectionResetError, urllib.error.URLError) as e:
                reason = e.reason if isinstance(e, urllib.error.URLError) and not isinstance(e, urllib.error.HTTPError) else e
                if not isinstance(reason, ConnectionResetError):
                    raise
                # Windows pot reiniciar la connexió quan el servidor rebutja la petició sense llegir-ne el cos.
                # Es comprova que no ha canviat res i es torna a exigir un 403.
                resets += 1
                assert org_state(n) == before and disk_org(n) == disk_before
                if attempt == 2:
                    raise
                time.sleep(.5)
        assert code == 403, f"HTTP {code}"
        assert org_state(n) == before and disk_org(n) == disk_before
        extra = f" ({resets} connexions reiniciades abans, sense canvis)" if resets else ""
        return "POST /api/organismes des de https://example.org → 403; cap canvi" + extra
    check("Protecció contra altres orígens", csrf)

    def first():
        go(pg, n, "/?lang=es")
        pg.get_by_role("heading", name="¿Qué quieres que haga tu organismo?").wait_for()
        assert pg.evaluate("document.documentElement.lang") == "es"
        pg.wait_for_function("() => [...document.images].every(i => i.complete)")
        shot(pg, "02-primer-inicio")
        return "Primera pantalla en castellà, 1440×900"
    check("Primer inici en castellà", first)

    def gallery():
        pg.get_by_role("button", name="Ver todas las plantillas", exact=True).click()
        pg.wait_for_timeout(1000)
        pg.wait_for_function("() => [...document.images].every(i => i.complete)")
        txt = pg.locator("body").inner_text()
        assert "Reglas de Google Ads" in txt and "Memoria compartida" in txt, txt[:1000]
        shot(pg, "03-galeria-plantillas")
        shot(pg, "03-galeria-plantillas-completa", full=True)
        return "Galeria completa visible"
    check("Galeria de plantilles", gallery)

    def create():
        INFO["gallery_buttons"] = pg.locator("button:visible").all_inner_texts()
        candidates = pg.locator("button:visible", has_text="Memoria compartida")
        assert candidates.count() > 0, INFO["gallery_buttons"]
        candidates.first.click()
        pg.wait_for_timeout(1200)
        if org_state(n)["primera_vegada"]:
            INFO["creation_intermediate"] = pg.locator("body").inner_text()[:2500]
            b = pg.get_by_role("button", name="Crear este organismo", exact=True)
            if b.count() == 1:
                b.click()
        pg.wait_for_selector(".barra", timeout=15000)
        pg.wait_for_timeout(1000)
        st = org_state(n)
        assert st["primera_vegada"] is False, st
        assert len(st["organismes"]) == 1 and st["organismes"][0]["plantilla_origen"] == "multi-llm-context", st
        o0 = st["organismes"][0]
        assert o0["nom"] == "Memoria compartida", "Nom de l'organisme: " + str(o0["nom"])
        assert o0["id"] == "multi-llm-context", o0
        assert "Multi-LLM Context" not in pg.locator("body").inner_text()
        shot(pg, "04-organisme-memoria-compartida")
        return o0
    check("Creació de Memoria compartida des de la interfície", create)

    def organism():
        nav(pg, "Inicio")
        txt = pg.locator("body").inner_text()
        assert "Esta página muestra el organismo actual" in txt, txt[:1200]
        assert f"9xADN v{VERSION}" in txt
        assert pg.evaluate("document.documentElement.lang") == "es"
        shot(pg, "04-organismo")
        pg.mouse.move(5, 880)
        nav(pg, "Memoria")
        pg.wait_for_selector("h1:has-text('Memoria')")
        shot(pg, "05-memoria")
        return f"Pàgina de l'organisme i Memoria en castellà; peu 9xADN v{VERSION}"
    check("Pàgina de l'organisme", organism)

    def settings():
        nav(pg, "Ajustes")
        pg.get_by_text("Métricas anónimas", exact=True).wait_for()
        txt = pg.locator("body").inner_text()
        assert "Encendidas por defecto" in txt
        assert txt.index("Métricas anónimas") < txt.index("Réplica entre dispositivos")
        toggle = pg.locator("button[data-a='met']").first
        assert toggle.is_visible()
        box = toggle.bounding_box()
        assert box and box["y"] < 900, box
        shot(pg, "06-ajustes")
        return "Métricas anónimas i un únic control per desactivar-les, a dalt d'Ajustes"
    check("Ajustes i telemetria", settings)

    def replica():
        api(n, "/api/replica")
        b = pg.locator("button.set-obrir", has_text="Réplica entre dispositivos").first
        b.click()
        boto_desa_replica(pg).wait_for()
        txt = pg.locator("body").inner_text()
        assert "La réplica está cifrada de extremo a extremo" in txt, txt[:1500]
        shot(pg, "07-ajustes-replica", full=True)
        return "Secció Réplica visible; indica xifratge d'extrem a extrem"
    check("Ajustes: Réplica", replica)
    pg.context.close()

def replication(browser, binary):
    A, B = make_node("A"), make_node("B")
    sync = TMP / "sync-shared"
    sync.mkdir()
    state = {}

    def start_replicas():
        for n in (A, B):
            with socket.socket() as s:
                s.bind(("127.0.0.1", 0))
                port = s.getsockname()[1]
            assert port != 18787
            c = cmd([binary, "inicialitza", "--casa", n["casa"], "--node",
                     "dispositiu:prova-" + n["name"].lower(), "--propietari", "propietari-prova"],
                    env={**n["env"], "XEN_NODE_SENSE_NAVEGADOR": "1"})
            assert c["exit"] == 0, c
            n["bustia"].mkdir(parents=True, exist_ok=True)
            os.chmod(n["bustia"], 0o700)
            p = launch(n, binary, ["panell", "--casa", n["casa"], "--bustia", n["bustia"],
                                   "--addr", f"127.0.0.1:{port}"])
            n["url"] = f"http://127.0.0.1:{port}"
            for _ in range(100):
                if p.poll() is not None:
                    raise RuntimeError(f'La instància {n["name"]} ha acabat: {p.returncode}')
                try:
                    st = api(n, "/api/estat")
                    assert st["versio"] == VERSION
                    break
                except (urllib.error.URLError, ConnectionError, OSError):
                    time.sleep(.15)
            else:
                raise RuntimeError("Timeout de la instància " + n["name"])
        assert A["url"] != B["url"]
        ids = []
        for n in (A, B):
            o = api(n, "/api/organismes", {"nom": "SECRETO_ORGANISMO_PLATAFORMAS",
                                          "missio": "SECRETO_MISION_PLATAFORMAS"})
            ids.append(o.get("id") or o.get("organisme", {}).get("id"))
        assert ids[0] and ids[0] == ids[1], ids
        state["oid"] = ids[0]
        return f'Dues instàncies independents: {A["url"]} i {B["url"]}'

    if not check("Dues instàncies per a la rèplica", start_replicas):
        return

    def pair():
        methods = []
        for me, other in ((A, B), (B, A)):
            pg = new_page(browser)
            try:
                # Creació visual: aquestes instàncies poden mostrar encara la primera pantalla.
                # Si és així, es configura amb la mateixa API que fa servir el panell.
                pg.goto(me["url"] + "/?lang=es", wait_until="domcontentloaded")
                if MAC and VERSION >= "0.06.8":
                    pg.wait_for_selector("h1, button[data-a='locskip']")
                    salta_benvinguda_mac(pg)
                if WIN and VERSION >= "0.06.7":
                    pg.wait_for_selector("h1, button[data-a='winskip']")
                    skip = pg.get_by_role("button", name="Usarlo sin instalar", exact=True)
                    if skip.count() and skip.is_visible():
                        skip.click()
                pg.wait_for_selector("h1")
                if not pg.locator(".barra").count():
                    INFO.setdefault("replica_ui", {})[me["name"]] = pg.locator("body").inner_text()[:800]
                    api(me, "/api/replica", {"carpeta": str(sync)})
                    code = api(other, "/api/replica")["parell"]
                    api(me, "/api/replica/dispositiu", {"parell": code, "autoritza": True})
                    methods.append(me["name"] + ": API")
                else:
                    open_replica(pg, me)
                    folder = pg.locator('#e-rpl, [aria-label="Carpeta de sincronización"], [placeholder="Carpeta de sincronización"]').first
                    folder.fill(str(sync))
                    boto_desa_replica(pg).click()
                    pg.wait_for_timeout(800)
                    code = api(other, "/api/replica")["parell"]
                    field = pg.locator('[aria-label="Pega el código de emparejamiento del otro dispositivo"], [placeholder="Pega el código de emparejamiento del otro dispositivo"]').first
                    field.fill(code)
                    pg.get_by_role("button", name="Autorizar", exact=True).click()
                    for _ in range(20):
                        if api(me, "/api/replica").get("dispositius"):
                            break
                        time.sleep(.25)
                    methods.append(me["name"] + ": interfície")
            finally:
                pg.context.close()
        for me, other in ((A, B), (B, A)):
            v, w = api(me, "/api/replica"), api(other, "/api/replica")
            assert v.get("carpeta") and os.path.realpath(v["carpeta"]) == os.path.realpath(sync), (me["name"], v.get("carpeta"))
            assert w["device_id"] in json.dumps(v.get("dispositius")), (me["name"], v.get("dispositius"))
            assert v.get("xifrat") is True
        return "Aparellament mutu i carpeta compartida; " + ", ".join(methods)
    if not check("Aparellament de la rèplica", pair):
        return

    rule = "SECRETO_REGLA_PLATAFORMAS_NO_APLICAR_SIN_APROBAR"
    def sync_rule():
        oid = state["oid"]
        api(A, "/api/organismes/regles", {"organisme": oid, "accio": "crea",
                                        "titol": "SECRETO_TITULO_PLATAFORMAS", "regla": rule})
        sa = api(A, "/api/replica/sync", {})
        sb = api(B, "/api/replica/sync", {})
        vb = api(B, "/api/replica")
        conflicts = vb.get("conflictes") or []
        INFO["replication"] = {"A": sa.get("darrer_estat"), "B": sb.get("darrer_estat"), "conflicts_B": conflicts}
        assert any(c.get("remot") == rule and c.get("organisme_id") == oid for c in conflicts), INFO["replication"]
        b = api(B, "/api/organismes")
        active = [r.get("regla") for o in b["organismes"] for r in (o.get("regles_humanes") or [])]
        assert rule not in active, "La regla s'ha aplicat a B abans de l'aprovació"
        pg = new_page(browser)
        try:
            pg.goto(B["url"] + "/?lang=es", wait_until="domcontentloaded")
            pg.wait_for_selector("h1")
            pg.wait_for_timeout(800)
            if pg.locator(".barra").count():
                open_replica(pg, B)
                shot(pg, "08-replica-pendiente-B", full=True)
            else:
                shot(pg, "08-replica-B")
        finally:
            pg.context.close()
        return f'A: {sa.get("darrer_estat")}; B: {sb.get("darrer_estat")}; {len(conflicts)} canvi(s) pendent(s) a B, encara no aplicat'
    check("Rèplica d'una regla pendent", sync_rule)

    def replica_rows():
        vb = api(B, "/api/replica")
        pg = new_page(browser)
        try:
            pg.goto(B["url"] + "/?lang=es", wait_until="domcontentloaded")
            pg.wait_for_selector("h1")
            pg.wait_for_timeout(800)
            assert pg.locator(".barra").count(), "B no mostra el panell"
            open_replica(pg, B)
            rows = pg.locator("li.org-f")
            texts = [rows.nth(i).inner_text() for i in range(rows.count())]
            revoke = pg.get_by_role("button", name="Revocar", exact=True).count()
            shot(pg, "09-replica-files-B", full=True)
        finally:
            pg.context.close()
        own = vb.get("device_id")
        seen = vb.get("dispositius_vistos") or []
        ids = [d.get("device_id") for d in seen]
        assert own not in ids, ("aquest ordinador surt a la llista", ids)
        assert len(ids) == len(set(ids)) == 1, ids
        assert len(texts) == 1 and revoke == 1, (texts, revoke)
        assert vb.get("device_name") not in texts[0], texts
        return f"files: {texts}; Revocar: {revoke}; dispositius_vistos: {len(ids)}"
    check("Réplica: una fila per ordinador aparellat", replica_rows)

    def pending_text():
        pg = new_page(browser)
        try:
            pg.goto(B["url"] + "/?lang=es", wait_until="domcontentloaded")
            pg.wait_for_selector("h1")
            pg.wait_for_timeout(800)
            open_replica(pg, B)
            body = pg.locator("body").inner_text()
            spans = pg.locator(".repl-conflicte-text")
            shown = [spans.nth(i).inner_text() for i in range(spans.count())]
            shot(pg, "10-replica-canvi-pendent-B", full=True)
        finally:
            pg.context.close()
        assert rule in body, "el canvi pendent no mostra el text de la regla"
        assert not re.search(r"regla: rh-", body), "el canvi pendent mostra l'identificador"
        assert shown and all(x.strip() == rule for x in shown), shown
        return f"text mostrat: {shown}"
    check("Canvi pendent amb el text de la regla", pending_text)

    def encrypted():
        secrets = ["SECRETO_ORGANISMO_PLATAFORMAS", "SECRETO_MISION_PLATAFORMAS",
                   "SECRETO_TITULO_PLATAFORMAS", rule, "Ask before changing a saved rule",
                   "dispositiu:prova-a", "dispositiu:prova-b"]
        files = [p for p in sync.rglob("*") if p.is_file()]
        assert len(files) >= 2, [str(p) for p in files]
        listing = []
        for p in files:
            data = p.read_bytes()
            rel = str(p.relative_to(sync))
            for s in [*secrets, *[api(n, "/api/replica")["parell"] for n in (A, B)]]:
                enc = s.encode()
                assert enc not in data and s not in rel, f"Text llegible a {rel}"
                assert base64.b64encode(enc) not in data, f"Contingut base64 llegible a {rel}"
            d = json.loads(data)
            assert d.get("format") == "9xadn-replica-x1" and d.get("xifrat") and d.get("signatura"), (rel, list(d))
            listing.append({"file": rel, "bytes": len(data), "fields": list(d)})
        for n in (A, B):
            for kp in n["casa"].glob("*.clau"):
                key = kp.read_bytes().strip()
                for p in files:
                    assert key and key not in p.read_bytes(), "Clau privada a la carpeta compartida"
        INFO["shared_files"] = listing
        grep = shutil.which("grep")
        if grep:
            c = cmd([grep, "-RIl", "-F", "-e", "SECRETO_", "-e", rule, sync])
            assert c["exit"] == 1, c
        return f"{len(files)} fitxers xifrats i signats; cap nom, missió, regla ni clau en clar"
    check("Carpeta compartida sense text llegible", encrypted)
    check("Dades i claus de les instàncies de rèplica", lambda: [check_data(A), check_data(B)])

def prepare_mac():
    arch = platform.machine()
    arm = arch in ("arm64", "aarch64")
    zname = "9xADN-macos-apple-silicon.zip" if arm else "9xADN-macos-intel.zip"
    cli = DL / ("xen-node-darwin-arm64" if arm else "xen-node-darwin-amd64")
    os.chmod(cli, 0o755)
    ext = TMP / "aplicacio"
    ext.mkdir()
    app = ext / "9xADN.app"
    z = DL / zname

    def unpack():
        quarantine(z)
        INFO["quarantine_zip"] = cmd(["xattr", "-p", "com.apple.quarantine", z])
        c = cmd(["ditto", "-x", "-k", z, ext])
        assert c["exit"] == 0 and app.is_dir(), c
        inner = app / "Contents" / "MacOS" / "xen-node"
        assert inner.is_file() and os.access(inner, os.X_OK), "El binari intern no és executable"
        INFO["quarantine_after_extract"] = {
            "app": cmd(["xattr", "-p", "com.apple.quarantine", app]),
            "inner": cmd(["xattr", "-p", "com.apple.quarantine", inner])}
        quarantine(app)
        quarantine(cli)
        INFO["file"] = {"inner": cmd(["file", inner]), "cli": cmd(["file", cli])}
        return f"{zname} descomprimit amb ditto; binari executable"
    if not check("Descompressió de l'aplicació macOS", unpack):
        return None, None

    def gatekeeper():
        inner = app / "Contents" / "MacOS" / "xen-node"
        g = {
            "sw_vers": cmd(["sw_vers"]),
            "gatekeeper_status": cmd(["spctl", "--status"]),
            "spctl_app": cmd(["spctl", "--assess", "--type", "execute", "-vv", app]),
            "codesign_app": cmd(["codesign", "-dv", "--verbose=4", app]),
            "codesign_inner": cmd(["codesign", "-dv", "--verbose=4", inner]),
            "codesign_cli": cmd(["codesign", "-dv", "--verbose=4", cli]),
            "codesign_verify": cmd(["codesign", "--verify", "--deep", "--strict", "--verbose=2", app]),
            "spctl_cli": cmd(["spctl", "--assess", "--type", "execute", "-vv", cli]),
            "quarantine_app": cmd(["xattr", "-p", "com.apple.quarantine", app]),
            "quarantine_inner": cmd(["xattr", "-p", "com.apple.quarantine", inner]),
        }
        def kind(c):
            s = c["output"]
            if "not signed at all" in s:
                return "sense signar"
            if "adhoc" in s:
                return "signatura ad hoc"
            if "Authority=" in s:
                return "signat amb certificat"
            return "indeterminat"
        g["signature"] = {"app": kind(g["codesign_app"]), "inner": kind(g["codesign_inner"]), "cli": kind(g["codesign_cli"])}
        g["code_resources"] = (app / "Contents" / "_CodeSignature" / "CodeResources").is_file()
        g["bundle_files"] = sorted(str(x.relative_to(app)) for x in app.rglob("*") if x.is_file())
        INFO["gatekeeper"] = g
        return json.dumps({"spctl": g["spctl_app"], "signature": g["signature"],
                           "gatekeeper": g["gatekeeper_status"]}, ensure_ascii=False)
    check("Diagnosi de Gatekeeper", gatekeeper)

    def sealed():
        g = INFO["gatekeeper"]
        v = g["codesign_verify"]
        assert g["code_resources"], "falta Contents/_CodeSignature/CodeResources"
        assert v["exit"] == 0, v
        assert "valid on disk" in v["output"] and "satisfies its Designated Requirement" in v["output"], v
        return json.dumps({"codesign_verify": v, "files": g["bundle_files"]}, ensure_ascii=False)
    check("Signatura del paquet sencer (codesign --verify --deep --strict)", sealed)
    check("Icona nova de l'aplicació", lambda: extract_icon(app))

    n = make_node("app")
    default_data = ORIGINAL_HOME / "Library" / "Application Support" / "9xADN"
    existed = default_data.exists()

    def quarantined():
        try:
            c = mac_open(n, app, browser=True)
            started = False
            try:
                wait_panel(n, seconds=10)
                started = True
            except RuntimeError:
                pass
            desktop("00-macos-primer-intento-cuarentena")
            dialog_js = 'const se = Application("System Events");\nlet out = [];\nfor (const pr of se.processes()) {\n  try {\n    for (const w of pr.windows()) {\n      let texts = [], buttons = [], title = "";\n      try { texts = w.staticTexts().map(t => String(t.value() || t.name() || "")); } catch (e) {}\n      try { buttons = w.buttons().map(b => String(b.name() || "")); } catch (e) {}\n      try { title = String(w.name() || ""); } catch (e) {}\n      if (texts.length || buttons.length) out.push(pr.name() + " | " + title + " | " + texts.join(" / ") + " | botons: " + buttons.join(", "));\n    }\n  } catch (e) {}\n}\nout.join("\\n");'
            dialog = cmd(["osascript", "-l", "JavaScript", "-e", dialog_js], timeout=30)
            INFO.setdefault("quarantined_launch", {})["dialog"] = dialog
            (OUT / "00-macos-avis-quarantena.txt").write_text(dialog["output"] + "\n", encoding="utf-8")
            logs = cmd(["log", "show", "--last", "2m", "--style", "compact", "--predicate",
                        '(process == "CoreServicesUIAgent" OR process == "syspolicyd") AND (eventMessage CONTAINS[c] "9xADN" OR eventMessage CONTAINS[c] "xen-node")'],
                       timeout=25)
            # Conserva el text de l'avís llegit abans; si no, la comprovació el veia buit.
            INFO["quarantined_launch"] = {"dialog": INFO.get("quarantined_launch", {}).get("dialog", dialog),
                                          "open": c, "started": started,
                                          "logs": {"exit": logs["exit"], "output": logs["output"][-5000:]}}
            # Tanca l'avís amb «Done», com faria l'usuari. No mou l'app a la paperera.
            dismiss_js = 'const se = Application("System Events");\nlet found = [];\nfor (const pr of se.processes()) {\n  try {\n    for (const w of pr.windows()) {\n      try {\n        for (const b of w.buttons()) {\n          if (b.name() === "Done" || b.name() === "Cancel") {\n            found.push(pr.name() + ": " + b.name());\n            b.click();\n          }\n        }\n      } catch (e) {}\n    }\n  } catch (e) {}\n}\nfound.join(", ");'
            dismiss = cmd(["osascript", "-l", "JavaScript", "-e", dismiss_js], timeout=30)
            INFO["quarantined_launch"]["dismiss_attempt"] = dismiss
            time.sleep(1)
        finally:
            stop_all_primary()
            reset_launchctl()
        text = INFO["quarantined_launch"].get("dialog", {}).get("output", "")
        low = text.lower()
        assert "damaged" not in low and "dañad" not in low and "malmesa" not in low, "Avís de «malmesa»: " + text
        if not started:
            assert "could not verify" in low or "not opened" in low or "cannot be opened" in low, "No s'ha llegit l'avís de Gatekeeper: " + text
        return (("L'aplicació amb quarantena ha arrencat sense mostrar cap bloqueig"
                 if started else "L'aplicació amb quarantena no ha arrencat; el sistema l'ha retingut")
                + " · avís: " + " ".join(text.split()))
    check("Primer intent amb quarantena", quarantined)

    def approved():
        # Equivalent, només en aquest runner, a l'aprovació manual de l'usuari.
        # No es desactiva Gatekeeper globalment.
        c = cmd(["xattr", "-dr", "com.apple.quarantine", app])
        c2 = cmd(["xattr", "-d", "com.apple.quarantine", cli])
        INFO["quarantine_removed_for_functional_tests"] = {"app": c, "cli": c2}
        try:
            o = mac_open(n, app, browser=True)
            if o["exit"] != 0:
                # Si l'avís anterior continua impedint obrir aquest paquet,
                # es prova una còpia nova del mateix zip verificat.
                INFO["first_approved_open_error"] = o
                # Tanquem només el procés dels avisos de seguretat d'aquest runner.
                INFO["dialog_cleanup"] = cmd(["killall", "CoreServicesUIAgent"])
                fresh = TMP / "aplicacio-aprovada"
                fresh.mkdir()
                c3 = cmd(["ditto", "-x", "-k", z, fresh])
                assert c3["exit"] == 0, c3
                fresh_app = fresh / "9xADN.app"
                cmd(["xattr", "-dr", "com.apple.quarantine", fresh_app])
                time.sleep(1)
                o = mac_open(n, fresh_app, browser=True)
            assert o["exit"] == 0, o
            wait_panel(n, seconds=30)
            detail = verify_panel(n)
            time.sleep(2)
            desktop("00-macos-app-oberta")
            INFO["default_home_data_created_by_app"] = {"before": existed, "after": default_data.exists()}
            check("Dades i claus (open 9xADN.app)", lambda: check_data(n))
        finally:
            stop_all_primary()
            reset_launchctl()
        return "open 9xADN.app després de retirar la quarantena al runner · " + detail
    check("Arrencada amb open 9xADN.app", approved)
    return app / "Contents" / "MacOS" / "xen-node", cli

def prepare_windows():
    exe = DL / "xen-node-windows-amd64.exe"
    def windows_security():
        info = {"os": ps("Get-CimInstance Win32_OperatingSystem | Select-Object Caption,Version,BuildNumber | ConvertTo-Json"),
                "authenticode": ps(f"$s=Get-AuthenticodeSignature -LiteralPath {psq(exe)}; "
                                   "[pscustomobject]@{Status=$s.Status.ToString();Message=$s.StatusMessage;"
                                   "Signer=if($s.SignerCertificate){$s.SignerCertificate.Subject}else{$null}} | ConvertTo-Json"),
                "streams_after_curl": ps(f"Get-Item -LiteralPath {psq(exe)} -Stream * | Select-Object Stream,Length | ConvertTo-Json"),
                "policy": ps("Get-ItemProperty 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer' -ErrorAction SilentlyContinue | Select-Object SmartScreenEnabled | ConvertTo-Json"),
                "defender": ps("try { Get-MpComputerStatus | Select-Object AMServiceEnabled,AntivirusEnabled,RealTimeProtectionEnabled | ConvertTo-Json } catch { $_.Exception.Message }")}
        z = str(exe) + ":Zone.Identifier"
        with open(z, "w", encoding="ascii", newline="") as f:
            f.write(f"[ZoneTransfer]\r\nZoneId=3\r\nReferrerUrl=https://github.com/qtorb/9xadn-web/releases/tag/{TAG}\r\nHostUrl={BASE_URL}xen-node-windows-amd64.exe\r\n")
        info["zone_after_simulating_browser"] = ps(f"Get-Content -LiteralPath {psq(exe)} -Stream Zone.Identifier")
        info["powershell_sha256"] = ps(f"(Get-FileHash -LiteralPath {psq(exe)} -Algorithm SHA256).Hash")
        assert info["authenticode"]["exit"] == 0, info
        assert info["powershell_sha256"]["output"].lower() == INFO["checksums"]["xen-node-windows-amd64.exe"]
        INFO["windows_security"] = info
        return "Authenticode: " + " ".join(info["authenticode"]["output"].split()) + "; SHA-256 correcte"
    check("Diagnosi de Windows SmartScreen", windows_security)
    return exe, None

def main():
    browser = None
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        try:
            if not check("Descàrrega i sumes de verificació", download):
                return 1
            if os.environ.get("GITHUB_ACTIONS") == "true":
                for port in range(18790, 18810):
                    with socket.socket() as s:
                        s.settimeout(.1)
                        if s.connect_ex(("127.0.0.1", port)) == 0:
                            raise RuntimeError(f"El port {port} ja està ocupat abans de la prova")
            if MAC:
                binary, cli = prepare_mac()
            elif WIN:
                binary, cli = prepare_windows()
            else:
                binary, cli = DL / "xen-node-linux-amd64", None
                os.chmod(binary, 0o755)

            if binary is not None:
                n = make_node("principal")
                def direct():
                    p = launch(n, binary, browser=WIN)
                    wait_panel(n, seconds=30, proc=p)
                    return verify_panel(n)
                name = "Arrencada de l'executable de Windows" if WIN else "Arrencada directa del binari intern"
                started = check(name, direct)
                browser = pw.chromium.launch()
                if started:
                    if WIN:
                        time.sleep(2)
                        desktop("00-windows-app-oberta")
                    if WIN and VERSION >= "0.06.7":
                        check("v0.06.7: benvinguda de Windows i ús sense instal·lar", lambda: proves_v0067_windows_benvinguda(browser, n))
                    ui_tests(browser, n)
                    check("Dades i claus", lambda: check_data(n))
                    check("MCP del binari de l'aplicació", lambda: mcp_test(n, binary, "app"))
                    if VERSION >= "0.06.6":
                        check("v0.06.6: etiqueta de la carpeta de rèplica", lambda: proves_v0066(browser, n, binary))
                        check("v0.06.6: plantilles de defensa", lambda: proves_v0066_plantilles(browser, n))
                        check("v0.06.6: proposta només al seu organisme i MCP sense arguments", lambda: proves_v0066_proposta(browser, n, binary))
                        check("v0.06.6: panell tècnic, 10 esdeveniments", lambda: proves_v0066_tecnic(browser, n))
                        check("v0.06.6: MCP sense arguments amb la carpeta per defecte", lambda: proves_v0066_mcp(binary))
                        if WIN:
                            check("v0.06.6: ACL privada a Windows en carpeta personalitzada", lambda: proves_v0066_acl(binary))
                    if VERSION >= "0.06.7":
                        check("v0.06.7: passos i següent acció a cada pantalla", lambda: proves_v0067_passos(browser, n))
                    if cli:
                        check("MCP del binari CLI independent", lambda: mcp_test(n, cli, "cli"))
                    def csrf_after():
                        before = org_state(n)
                        code, _ = raw(n, "/api/organismes", {"nom": "PRUEBA_ORIGEN_EXTERNO", "missio": "No debe crearse"},
                                      origin="https://example.org")
                        assert code == 403, code
                        assert org_state(n) == before
                        return "També retorna 403 amb un organisme ja creat; cap canvi"
                    check("Protecció contra altres orígens després de crear", csrf_after)
                stop_all_primary()
                replication(browser, binary)
        except Exception as e:
            err = traceback.format_exc()
            (OUT / "fatal.log").write_text(redact(err), encoding="utf-8")
            RESULTS.append({"name": "Execució general", "status": "FAIL", "detail": redact(str(e))})
        finally:
            try:
                if browser:
                    browser.close()
            except Exception:
                pass
            stop_all_primary()
            reset_launchctl()
            for p in [*TMP.glob("app-*.log"), *TMP.glob("mcp-*.stderr")]:
                (OUT / (p.name + ".txt")).write_text(redact(p.read_text(encoding="utf-8", errors="replace")), encoding="utf-8")
            save()
            shutil.rmtree(TMP, ignore_errors=True)
    fails = [r for r in RESULTS if r["status"] == "FAIL"]
    print(f"RESUM: {len(RESULTS)-len(fails)}/{len(RESULTS)} OK", flush=True)
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
