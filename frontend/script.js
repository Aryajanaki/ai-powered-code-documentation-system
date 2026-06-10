// script.js — Frontend logic for AI Code Documentation Generator

const API_BASE       = "http://localhost:5000";
const SUPPORTED_EXTS = new Set(["py","js","java","cpp","c","h","ts","go","rs","php","rb","kt","cs"]);

let selectedFiles = [];
let currentDocs   = {};
let currentDoc    = "";
let uploadMode    = "mixed";


// ══════════════════════════════════════════════════════════════════════════════
// INIT
// ══════════════════════════════════════════════════════════════════════════════

document.addEventListener("DOMContentLoaded", () => {
    // Tab switching
    document.querySelectorAll(".tab-btn").forEach(btn =>
        btn.addEventListener("click", () => {
            document.querySelectorAll(".tab-btn, .tab-content").forEach(el => el.classList.remove("active"));
            btn.classList.add("active");
            document.getElementById(`${btn.dataset.tab}-tab`).classList.add("active");
        })
    );

    // Drop zone
    const zone = document.getElementById("dropZone");
    zone.addEventListener("click",     () => _getInput().click());
    zone.addEventListener("dragover",  e  => { e.preventDefault(); zone.classList.add("drag-over"); });
    zone.addEventListener("dragleave", ()  => zone.classList.remove("drag-over"));
    zone.addEventListener("drop",      e  => {
        e.preventDefault();
        zone.classList.remove("drag-over");
        _collectDroppedFiles(e.dataTransfer.items);
    });

    document.getElementById("fileInputSingle").addEventListener("change", e => { _handleFiles(e.target.files); e.target.value = ""; });
    document.getElementById("fileInputFolder").addEventListener("change", e => { _handleFiles(e.target.files); e.target.value = ""; });
    document.getElementById("generateBtn").addEventListener("click", generate);
    document.getElementById("downloadBtn").addEventListener("click", downloadZip);
    document.getElementById("copyBtn").addEventListener("click",     copyDoc);
});


// ══════════════════════════════════════════════════════════════════════════════
// UPLOAD MODE
// ══════════════════════════════════════════════════════════════════════════════

function setUploadMode(mode) {
    uploadMode    = mode;
    selectedFiles = [];
    _clearFileList();
    ["single","folder","mixed"].forEach(m =>
        document.getElementById(`mode-${m}`).classList.toggle("active", m === mode)
    );
    const labels = {
        single: ["📄", "Drop a file here",           "or click to select a single file"],
        folder: ["📂", "Drop a folder here",          "or click to select a folder"],
        mixed:  ["📁", "Drop files or a folder here", "or click to select — supports mixed folders with subfolders"],
    };
    const [icon, title, sub] = labels[mode];
    document.getElementById("uploadIcon").textContent     = icon;
    document.getElementById("uploadTitle").textContent    = title;
    document.getElementById("uploadSubtitle").textContent = sub;
}

function _getInput() {
    return uploadMode === "folder"
        ? document.getElementById("fileInputFolder")
        : document.getElementById("fileInputSingle");
}

function _clearFileList() {
    const c = document.getElementById("selectedFiles");
    c.style.display = "none";
    c.innerHTML     = "";
}


// ══════════════════════════════════════════════════════════════════════════════
// FILE SELECTION
// ══════════════════════════════════════════════════════════════════════════════

function _handleFiles(fileList) {
    const all = Array.from(fileList).map(f => {
        f.relativePath = f.webkitRelativePath || f.relativePath || f.name;
        return f;
    });
    selectedFiles = all.filter(f => SUPPORTED_EXTS.has(f.name.split(".").pop().toLowerCase()));
    if (!selectedFiles.length && all.length)
        notify("No supported code files found.", "error");
    _renderFileList();
}

function _renderFileList() {
    const c = document.getElementById("selectedFiles");
    if (!selectedFiles.length) { c.style.display = "none"; return; }
    c.style.display = "block";
    c.innerHTML = `<h4>${selectedFiles.length === 1 ? "1 file selected" : `${selectedFiles.length} files selected`}</h4>`
        + selectedFiles.map(f => `
        <div class="file-item">
            <span class="file-name">${f.relativePath}</span>
            <span class="file-badge">${f.name.split(".").pop()}</span>
        </div>`).join("");
}

// Drag & drop: traverse FileSystemEntry tree
function _collectDroppedFiles(items) {
    const entries = Array.from(items).map(i => i.webkitGetAsEntry()).filter(Boolean);
    Promise.all(entries.map(e => _traverseEntry(e, ""))).then(arrays => _handleFiles(arrays.flat()));
}

function _traverseEntry(entry, path) {
    return new Promise(resolve => {
        if (entry.isFile) {
            entry.file(f => { f.relativePath = path + f.name; resolve([f]); });
        } else if (entry.isDirectory) {
            _readAllEntries(entry.createReader()).then(children =>
                Promise.all(children.map(c => _traverseEntry(c, path + entry.name + "/"))).then(a => resolve(a.flat()))
            );
        } else resolve([]);
    });
}

function _readAllEntries(reader) {
    return new Promise(resolve => {
        const all  = [];
        const read = () => reader.readEntries(batch => {
            if (!batch.length) return resolve(all);
            all.push(...batch); read();
        });
        read();
    });
}


// ══════════════════════════════════════════════════════════════════════════════
// GENERATE
// ══════════════════════════════════════════════════════════════════════════════

async function generate() {
    const btn     = document.getElementById("generateBtn");
    const btnText = btn.querySelector(".btn-text");
    const tab     = document.querySelector(".tab-btn.active").dataset.tab;

    if (tab === "upload" && !selectedFiles.length)
        return notify("Please select files or a folder.", "error");

    if (tab === "url") {
        const url = document.getElementById("repoUrl").value.trim();
        if (!url)                    return notify("Please enter a repository URL.", "error");
        if (!url.startsWith("http")) return notify("URL must start with http:// or https://", "error");
    }

    btn.disabled        = true;
    btnText.textContent = "Generating…";
    _setProgress("Analysing code — this may take a minute…");

    try {
        const form = new FormData();
        if (tab === "upload") {
            selectedFiles.forEach(f => form.append("files[]", f, f.relativePath || f.name));
        } else {
            form.append("repo_url", document.getElementById("repoUrl").value.trim());
        }

        const res    = await fetch(`${API_BASE}/analyze`, { method: "POST", body: form });
        const result = await res.json();
        if (!res.ok || !result.success) throw new Error(result.error || `Server error ${res.status}`);

        currentDocs = result.documents || {};
        currentDoc  = result.documentation;
        _renderTabs(currentDocs);

        const { files_analyzed = 0, errors = 0 } = result.stats || {};
        notify(errors
            ? `✅ Done! ${files_analyzed} analysed, ${errors} skipped.`
            : `✅ Done! ${files_analyzed} records analysed.`, "success", 5000);

    } catch (err) {
        notify(err.message.includes("Failed to fetch")
            ? `Cannot reach backend at ${API_BASE}. Is server.py running?`
            : err.message, "error", 8000);
    } finally {
        btn.disabled        = false;
        btnText.textContent = "Generate Documentation";
        _setProgress(null);
    }
}


// ══════════════════════════════════════════════════════════════════════════════
// OUTPUT
// ══════════════════════════════════════════════════════════════════════════════

function _renderTabs(docs) {
    const keys = Object.keys(docs);
    let bar = document.getElementById("docTabBar");
    if (!bar) {
        bar    = document.createElement("div");
        bar.id = "docTabBar";
        document.getElementById("markdownPreview").parentNode.insertBefore(bar, document.getElementById("markdownPreview"));
    }
    bar.innerHTML     = "";
    bar.style.display = keys.length > 1 ? "flex" : "none";
    keys.forEach((fname, i) => {
        const btn = document.createElement("button");
        btn.textContent = fname.replace("modules/", "").replace(".md", "").replace(/_/g, " ");
        if (i === 0) btn.classList.add("active-tab");
        btn.onclick = () => {
            currentDoc = docs[fname];
            _showDoc(docs[fname]);
            bar.querySelectorAll("button").forEach(b => b.classList.remove("active-tab"));
            btn.classList.add("active-tab");
        };
        bar.appendChild(btn);
    });
    currentDoc = docs[keys[0]];
    _showDoc(currentDoc);
}

function _showDoc(markdown) {
    document.getElementById("markdownPreview").innerHTML = marked.parse(markdown);
    const section = document.getElementById("outputSection");
    section.style.display = "block";
    section.scrollIntoView({ behavior: "smooth" });
}


// ══════════════════════════════════════════════════════════════════════════════
// DOWNLOAD / COPY
// ══════════════════════════════════════════════════════════════════════════════

async function downloadZip() {
    if (!Object.keys(currentDocs).length) {
        if (currentDoc) _downloadBlob(new Blob([currentDoc], { type: "text/markdown" }), "documentation.md");
        return;
    }
    if (typeof JSZip === "undefined") return notify("JSZip not loaded. Try refreshing.", "error");
    const zip    = new JSZip();
    const folder = zip.folder("documentation");
    Object.entries(currentDocs).forEach(([name, content]) => folder.file(name, content));
    try {
        const blob = await zip.generateAsync({ type: "blob" });
        _downloadBlob(blob, `documentation_${new Date().toISOString().slice(0, 10)}.zip`);
        notify("ZIP downloaded!", "success");
    } catch {
        notify("ZIP generation failed.", "error");
    }
}

function _downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob);
    Object.assign(document.createElement("a"), { href: url, download: filename }).click();
    URL.revokeObjectURL(url);
}

async function copyDoc() {
    if (!currentDoc) return;
    try {
        await navigator.clipboard.writeText(currentDoc);
        notify("Copied to clipboard!", "success");
    } catch {
        notify("Copy failed — use Download instead.", "error");
    }
}


// ══════════════════════════════════════════════════════════════════════════════
// UI HELPERS
// ══════════════════════════════════════════════════════════════════════════════

function _setProgress(msg) {
    let el = document.getElementById("progressMsg");
    if (!msg) { el?.remove(); return; }
    if (!el) {
        el    = document.createElement("p");
        el.id = "progressMsg";
        document.getElementById("generateBtn").insertAdjacentElement("afterend", el);
    }
    el.textContent = msg;
}

function notify(message, type = "info", duration = 4000) {
    const n = Object.assign(document.createElement("div"), {
        className:   `notification ${type}`,
        textContent: message,
    });
    document.body.appendChild(n);
    setTimeout(() => n.remove(), duration);
}
