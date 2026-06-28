import streamlit as st
from pathlib import Path
import os
import time

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileForge",
    page_icon="🗂️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

  /* ── Base ── */
  html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background-color: #0d0f14;
    color: #e8eaf0;
  }

  .stApp { background-color: #0d0f14; }

  /* ── Hide Streamlit chrome ── */
  #MainMenu, footer, header { visibility: hidden; }

  /* ── Hero header ── */
  .hero {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
  }
  .hero-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: #7b61ff;
    background: rgba(123,97,255,0.12);
    border: 1px solid rgba(123,97,255,0.3);
    padding: 4px 14px;
    border-radius: 20px;
    margin-bottom: 1rem;
  }
  .hero h1 {
    font-size: 3rem;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.1;
    margin: 0 0 0.5rem;
    background: linear-gradient(135deg, #ffffff 30%, #7b61ff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .hero p {
    color: #7a7f96;
    font-size: 1rem;
    font-weight: 400;
    margin: 0;
  }

  /* ── Operation selector cards ── */
  .op-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 10px;
    margin: 2rem 0 2.5rem;
  }
  .op-card {
    background: #181b24;
    border: 1px solid #23263a;
    border-radius: 14px;
    padding: 1.1rem 0.6rem;
    text-align: center;
    cursor: pointer;
    transition: border-color 0.2s, background 0.2s;
  }
  .op-card:hover  { border-color: #7b61ff; background: #1e2130; }
  .op-card.active { border-color: #7b61ff; background: rgba(123,97,255,0.12); }
  .op-card .icon { font-size: 1.6rem; margin-bottom: 0.4rem; }
  .op-card .label {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #9fa4ba;
  }
  .op-card.active .label { color: #c4baff; }

  /* ── Panel ── */
  .panel {
    background: #181b24;
    border: 1px solid #23263a;
    border-radius: 18px;
    padding: 2rem 2.2rem 2.2rem;
    margin-bottom: 1.5rem;
  }
  .panel-title {
    font-size: 1rem;
    font-weight: 600;
    color: #c4baff;
    margin-bottom: 1.4rem;
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .panel-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: #23263a;
    margin-left: 6px;
  }

  /* ── Inputs ── */
  .stTextInput > div > div > input,
  .stTextArea > div > div > textarea {
    background: #0d0f14 !important;
    border: 1px solid #2e3248 !important;
    border-radius: 10px !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.92rem !important;
    padding: 0.65rem 0.9rem !important;
  }
  .stTextInput > div > div > input:focus,
  .stTextArea > div > div > textarea:focus {
    border-color: #7b61ff !important;
    box-shadow: 0 0 0 3px rgba(123,97,255,0.18) !important;
  }
  .stTextInput label, .stTextArea label, .stRadio label {
    color: #9fa4ba !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
  }

  /* ── Selectbox / Radio ── */
  .stRadio > div {
    flex-direction: column;
    gap: 6px;
  }
  .stRadio > div > label {
    background: #0d0f14;
    border: 1px solid #2e3248;
    border-radius: 9px;
    padding: 0.5rem 0.9rem;
    color: #c0c4d8 !important;
    font-size: 0.88rem !important;
    text-transform: none !important;
    letter-spacing: normal !important;
    font-weight: 400 !important;
    cursor: pointer;
    transition: border-color 0.15s;
  }
  .stRadio > div > label:hover { border-color: #7b61ff; }

  /* ── Buttons ── */
  .stButton > button {
    background: #7b61ff !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 1.8rem !important;
    letter-spacing: 0.03em;
    transition: background 0.2s, transform 0.1s !important;
  }
  .stButton > button:hover {
    background: #6a4fff !important;
    transform: translateY(-1px);
  }
  .stButton > button:active { transform: translateY(0); }

  /* ── Result box ── */
  .result-box {
    background: #0d0f14;
    border: 1px solid #2e3248;
    border-left: 3px solid #7b61ff;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: #c4baff;
    white-space: pre-wrap;
    word-break: break-all;
    margin-top: 1rem;
  }
  .result-box.error { border-left-color: #ff5f7e; color: #ff8fa3; }
  .result-box.success { border-left-color: #3ddbb0; color: #7effe0; }

  /* ── Divider ── */
  hr { border-color: #23263a; }

  /* ── File list item ── */
  .file-item {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #0d0f14;
    border: 1px solid #23263a;
    border-radius: 9px;
    padding: 0.55rem 0.9rem;
    margin-bottom: 6px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
    color: #9fa4ba;
  }
</style>
""", unsafe_allow_html=True)


# ── Helpers ──────────────────────────────────────────────────────────────────
WORKSPACE = Path("fileforge_workspace")
WORKSPACE.mkdir(exist_ok=True)

def full_path(name: str) -> Path:
    return WORKSPACE / name

def list_files():
    return sorted([f.name for f in WORKSPACE.iterdir() if f.is_file()])


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">Python · File System · CRUD</div>
  <h1>FileForge</h1>
  <p>Create, read, update, and delete files — right from your browser.</p>
</div>
""", unsafe_allow_html=True)


# ── Operation picker ──────────────────────────────────────────────────────────
ops = {
    "Create": ("✦", "CREATE"),
    "Read":   ("◎", "READ"),
    "Update": ("⟳", "UPDATE"),
    "Delete": ("⌫", "DELETE"),
}

if "op" not in st.session_state:
    st.session_state.op = "Create"

cols = st.columns(4)
for i, (label, (icon, _)) in enumerate(ops.items()):
    with cols[i]:
        active = "active" if st.session_state.op == label else ""
        st.markdown(f"""
        <div class="op-card {active}" onclick="">
          <div class="icon">{icon}</div>
          <div class="label">{label}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(label, key=f"op_{label}", use_container_width=True):
            st.session_state.op = label

op = st.session_state.op


# ── Workspace file list (sidebar strip) ──────────────────────────────────────
files = list_files()
if files:
    st.markdown(f"""<div class="panel">
      <div class="panel-title">📁 Workspace &nbsp;<span style='color:#4a4f6a;font-size:0.8rem;font-weight:400;text-transform:none;letter-spacing:0'>({len(files)} file{"s" if len(files)!=1 else ""})</span></div>
    """, unsafe_allow_html=True)
    for f in files:
        size = (WORKSPACE / f).stat().st_size
        st.markdown(f'<div class="file-item">📄 {f}<span style="margin-left:auto;color:#4a4f6a">{size} B</span></div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ── CREATE ────────────────────────────────────────────────────────────────────
if op == "Create":
    st.markdown('<div class="panel"><div class="panel-title">✦ Create a new file</div>', unsafe_allow_html=True)
    fname = st.text_input("File name", placeholder="notes.txt", key="c_name")
    content = st.text_area("File content", placeholder="Start writing…", height=160, key="c_content")
    if st.button("Create file →"):
        if not fname.strip():
            st.markdown('<div class="result-box error">⚠  Please enter a file name.</div>', unsafe_allow_html=True)
        else:
            p = full_path(fname.strip())
            if p.exists():
                st.markdown(f'<div class="result-box error">✗  "{fname}" already exists in the workspace.</div>', unsafe_allow_html=True)
            else:
                p.write_text(content)
                st.markdown(f'<div class="result-box success">✓  "{fname}" created successfully.</div>', unsafe_allow_html=True)
                time.sleep(0.4); st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# ── READ ──────────────────────────────────────────────────────────────────────
elif op == "Read":
    st.markdown('<div class="panel"><div class="panel-title">◎ Read a file</div>', unsafe_allow_html=True)
    if not files:
        st.markdown('<div class="result-box">No files in workspace yet. Create one first.</div>', unsafe_allow_html=True)
    else:
        fname = st.selectbox("Choose file", files, key="r_name")
        if st.button("Read file →"):
            p = full_path(fname)
            content = p.read_text()
            lines = content.count('\n') + 1 if content else 0
            st.markdown(f'<div style="font-size:0.75rem;color:#4a4f6a;margin:0.8rem 0 0.3rem;font-family:JetBrains Mono,monospace">{p.stat().st_size} bytes · {lines} line{"s" if lines!=1 else ""}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-box">{content if content else "<em style=\'color:#4a4f6a\'>Empty file</em>"}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ── UPDATE ────────────────────────────────────────────────────────────────────
elif op == "Update":
    st.markdown('<div class="panel"><div class="panel-title">⟳ Update a file</div>', unsafe_allow_html=True)
    if not files:
        st.markdown('<div class="result-box">No files in workspace yet.</div>', unsafe_allow_html=True)
    else:
        fname = st.selectbox("Choose file", files, key="u_name")
        action = st.radio("What would you like to do?", [
            "Rename the file",
            "Append text to the file",
            "Overwrite the file",
        ], key="u_action")

        if action == "Rename the file":
            new_name = st.text_input("New file name", placeholder="renamed.txt", key="u_newname")
            if st.button("Rename →"):
                if not new_name.strip():
                    st.markdown('<div class="result-box error">⚠  Enter a new name.</div>', unsafe_allow_html=True)
                else:
                    target = full_path(new_name.strip())
                    if target.exists():
                        st.markdown(f'<div class="result-box error">✗  "{new_name}" already exists.</div>', unsafe_allow_html=True)
                    else:
                        full_path(fname).rename(target)
                        st.markdown(f'<div class="result-box success">✓  Renamed to "{new_name}".</div>', unsafe_allow_html=True)
                        time.sleep(0.4); st.rerun()

        elif action == "Append text to the file":
            current = full_path(fname).read_text()
            st.markdown(f'<div class="result-box" style="margin-bottom:0.8rem;max-height:120px;overflow:auto">{current if current else "<em style=\'color:#4a4f6a\'>Empty</em>"}</div>', unsafe_allow_html=True)
            extra = st.text_area("Text to append", height=120, key="u_append")
            if st.button("Append →"):
                with open(full_path(fname), 'a') as f:
                    f.write("\n" + extra)
                st.markdown('<div class="result-box success">✓  Text appended.</div>', unsafe_allow_html=True)
                time.sleep(0.4); st.rerun()

        else:  # Overwrite
            new_content = st.text_area("New content (replaces everything)", height=160, key="u_overwrite")
            if st.button("Overwrite →"):
                full_path(fname).write_text(new_content)
                st.markdown('<div class="result-box success">✓  File overwritten.</div>', unsafe_allow_html=True)
                time.sleep(0.4); st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


# ── DELETE ────────────────────────────────────────────────────────────────────
elif op == "Delete":
    st.markdown('<div class="panel"><div class="panel-title">⌫ Delete a file</div>', unsafe_allow_html=True)
    if not files:
        st.markdown('<div class="result-box">No files in workspace yet.</div>', unsafe_allow_html=True)
    else:
        fname = st.selectbox("Choose file to delete", files, key="d_name")
        p = full_path(fname)
        size = p.stat().st_size
        st.markdown(f"""
        <div style="background:#1a0f14;border:1px solid #3d2030;border-radius:10px;padding:0.9rem 1.1rem;margin:0.8rem 0;font-size:0.85rem;color:#ff8fa3">
          ⚠ &nbsp;<strong style="color:#ffb3c1">{fname}</strong> &nbsp;({size} bytes) will be permanently deleted.
        </div>
        """, unsafe_allow_html=True)
        if st.button("Delete permanently →"):
            p.unlink()
            st.markdown(f'<div class="result-box success">✓  "{fname}" deleted.</div>', unsafe_allow_html=True)
            time.sleep(0.4); st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<hr style="margin:2.5rem 0 1rem">
<div style="text-align:center;font-size:0.75rem;color:#3a3f56;font-family:'JetBrains Mono',monospace">
  FileForge &nbsp;·&nbsp; Python File CRUD &nbsp;·&nbsp; Built with Streamlit
</div>
""", unsafe_allow_html=True)