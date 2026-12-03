# -*- coding: utf-8 -*-
"""
Design system cho SmartChoice AI.
Nền sáng sạch (#EEF2F6), thẻ trắng nổi khối (#FFFFFF), màu nhấn đậm rõ nét (#1D4ED8),
KHÔNG gradient, KHÔNG cắt header trên Streamlit Cloud, cỡ chữ lớn dễ đọc.
"""

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

:root {
  --bg: #EEF2F6;
  --surface: #FFFFFF;
  --subtle: #F1F5F9;
  --border: #CBD5E1;
  --border-light: #E2E8F0;
  --ink: #0F172A;
  --ink-2: #334155;
  --ink-3: #475569;
  --accent: #1D4ED8;
  --accent-hover: #1E40AF;
  --accent-soft: #EFF6FF;
  --accent-border: #93C5FD;
  --price: #DC2626;
  --good: #047857;
  --good-soft: #ECFDF5;
  --good-border: #6EE7B7;
  --bad: #B91C1C;
  --shadow: 0 2px 8px rgba(15, 23, 42, 0.07);
  --shadow-hover: 0 6px 16px rgba(15, 23, 42, 0.11);
  --radius: 14px;
}

html, body, [class*="css"], .stApp, button, input, textarea, select {
  font-family: 'Be Vietnam Pro', -apple-system, 'Segoe UI', Roboto, sans-serif !important;
}

/* ---------- Khung trang (không bao giờ bị thanh Share của Streamlit Cloud che mất) ---------- */
#MainMenu, footer, [data-testid="stDecoration"] { display: none !important; }
.stApp { background-color: var(--bg) !important; }
.block-container {
  max-width: 1120px !important;
  padding-top: 4.5rem !important;
  padding-bottom: 6rem !important;
  padding-left: 2rem !important;
  padding-right: 2rem !important;
}
[data-testid="stSidebar"] {
  background-color: var(--surface) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] .block-container {
  padding-top: 2rem !important;
  padding-left: 1.25rem !important;
  padding-right: 1.25rem !important;
}

/* ---------- Top Brand Banner (Nổi bật, phẳng, không gradient) ---------- */
.sc-header {
  display: flex;
  align-items: center;
  gap: 1.1rem;
  background-color: var(--accent);
  color: #FFFFFF;
  padding: 1.35rem 1.6rem;
  border-radius: 16px;
  margin-bottom: 1.25rem;
  box-shadow: 0 4px 14px rgba(29, 78, 216, 0.20);
}
.sc-logo {
  width: 52px;
  height: 52px;
  border-radius: 13px;
  background-color: #FFFFFF;
  color: var(--accent);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.65rem;
  flex-shrink: 0;
}
.sc-title {
  font-size: 1.75rem;
  font-weight: 800;
  color: #FFFFFF;
  margin: 0;
  line-height: 1.2;
  letter-spacing: -0.02em;
}
.sc-desc {
  font-size: 1rem;
  color: #DBEAFE;
  margin: 0.25rem 0 0 0;
  line-height: 1.45;
}

/* ---------- Sidebar ---------- */
.sb-brand { font-size: 1.2rem; font-weight: 800; color: var(--ink); }
.sb-sub { font-size: 0.9rem; color: var(--ink-3); margin-bottom: 1rem; }
.sb-status {
  display: flex; align-items: center; gap: 0.55rem;
  font-size: 0.92rem; font-weight: 700;
  padding: 0.65rem 0.85rem; border-radius: 10px; margin-bottom: 0.9rem;
}
.sb-status.ok { color: var(--good); background: var(--good-soft); border: 1.5px solid var(--good-border); }
.sb-status.warn { color: #92400E; background: #FEF3C7; border: 1.5px solid #F59E0B; }
.sb-dot { width: 9px; height: 9px; border-radius: 50%; background: currentColor; flex-shrink: 0; }
.sb-steps { margin: 0.5rem 0 0 0; padding: 0; list-style: none; counter-reset: s; }
.sb-steps li {
  counter-increment: s; position: relative;
  font-size: 0.92rem; color: var(--ink-2); line-height: 1.5;
  padding: 0 0 0.75rem 2.1rem;
}
.sb-steps li::before {
  content: counter(s); position: absolute; left: 0; top: 0;
  width: 1.5rem; height: 1.5rem; border-radius: 50%;
  background: var(--accent-soft); border: 1.5px solid var(--accent-border);
  font-size: 0.82rem; font-weight: 700; color: var(--accent);
  display: flex; align-items: center; justify-content: center;
}
.sb-label {
  font-size: 0.82rem; font-weight: 800; color: var(--ink);
  text-transform: uppercase; letter-spacing: 0.05em;
  margin: 1.2rem 0 0.6rem;
}

/* ---------- Welcome / Empty state (Gọn, nổi khối rõ ràng) ---------- */
.sc-empty {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-left: 5px solid var(--accent);
  border-radius: 16px;
  padding: 1.5rem 1.75rem;
  margin: 0.5rem 0 1.15rem;
  box-shadow: var(--shadow);
  display: flex;
  align-items: center;
  gap: 1.15rem;
}
.sc-empty-icon {
  width: 56px;
  height: 56px;
  border-radius: 14px;
  background: var(--accent-soft);
  border: 1.5px solid var(--accent-border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.8rem;
  flex-shrink: 0;
}
.sc-empty-title {
  font-size: 1.35rem;
  font-weight: 800;
  color: var(--ink);
  margin: 0 0 0.25rem;
}
.sc-empty-sub {
  font-size: 1rem;
  color: var(--ink-2);
  margin: 0;
  line-height: 1.5;
}
.sc-hint {
  font-size: 0.96rem;
  font-weight: 700;
  color: var(--ink);
  margin: 0.4rem 0 0.65rem;
}

/* ---------- Section Header ---------- */
.sc-section {
  display: flex; align-items: center; justify-content: space-between;
  margin: 1.35rem 0 0.85rem; gap: 0.75rem;
}
.sc-section-title { font-size: 1.22rem; font-weight: 800; color: var(--ink); margin: 0; }
.sc-count {
  font-size: 0.88rem; font-weight: 700; color: var(--accent);
  background: var(--accent-soft); border: 1.5px solid var(--accent-border);
  padding: 0.25rem 0.75rem; border-radius: 999px; white-space: nowrap;
}

/* ---------- Product Card (Rõ khối, sắc nét, chữ to) ---------- */
.pc {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem 1.3rem 1.1rem;
  margin-bottom: 1rem;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  height: calc(100% - 1rem);
  transition: box-shadow 0.15s ease, border-color 0.15s ease;
}
.pc:hover {
  border-color: var(--accent);
  box-shadow: var(--shadow-hover);
}
.pc.best {
  border: 2px solid var(--accent);
  border-top: 5px solid var(--accent);
}
.pc-top {
  display: flex; align-items: center; justify-content: space-between;
  gap: 0.5rem; margin-bottom: 0.55rem; min-height: 1.7rem;
}
.pc-brand {
  font-size: 0.82rem; font-weight: 800; color: var(--ink-2);
  background: var(--subtle); border: 1px solid var(--border);
  padding: 0.2rem 0.6rem; border-radius: 6px;
  text-transform: uppercase; letter-spacing: 0.05em;
}
.pc-badge {
  font-size: 0.82rem; font-weight: 700; color: #FFFFFF; background: var(--accent);
  padding: 0.24rem 0.7rem; border-radius: 999px; white-space: nowrap;
}
.pc-name {
  font-size: 1.18rem; font-weight: 800; color: var(--ink);
  line-height: 1.38; margin: 0 0 0.4rem;
}
.pc-price {
  font-size: 1.38rem; font-weight: 800; color: var(--price);
  font-variant-numeric: tabular-nums; margin-bottom: 0.8rem;
}
.pc-price small {
  font-size: 0.82rem; font-weight: 600; color: var(--ink-3); margin-left: 0.35rem;
}
.pc-specs {
  list-style: none; margin: 0 0 0.85rem; padding: 0;
  border-top: 1px solid var(--border-light);
}
.pc-specs li {
  display: flex; justify-content: space-between; gap: 0.8rem;
  font-size: 0.94rem; padding: 0.48rem 0;
  border-bottom: 1px solid var(--border-light);
}
.pc-specs li span:first-child { color: var(--ink-3); font-weight: 600; flex-shrink: 0; }
.pc-specs li span:last-child { color: var(--ink); font-weight: 600; text-align: right; }
.pc-reason {
  font-size: 0.95rem; color: var(--ink); line-height: 1.55;
  background: var(--accent-soft);
  border-left: 3.5px solid var(--accent);
  border-radius: 0 10px 10px 0;
  padding: 0.7rem 0.85rem;
  margin-bottom: 0.95rem;
}
.pc-reason b { color: var(--accent); }
.pc-links { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.45rem; margin-top: auto; }
.pc-links.two { grid-template-columns: repeat(2, 1fr); }
.pc-links a {
  display: flex; align-items: center; justify-content: center;
  padding: 0.52rem 0.35rem; border-radius: 9px;
  font-size: 0.88rem; font-weight: 700; white-space: nowrap;
  color: var(--ink) !important; text-decoration: none !important;
  background: var(--subtle); border: 1.5px solid var(--border);
  transition: all 0.15s ease;
}
.pc-links a:hover {
  color: #FFFFFF !important;
  border-color: var(--accent);
  background: var(--accent);
}
.pc-links a.primary {
  color: #FFFFFF !important;
  background: #EE4D2D;
  border-color: #EE4D2D;
}
.pc-links a.primary:hover {
  color: #FFFFFF !important;
  background: #D73211;
  border-color: #D73211;
}

/* ---------- Compare: selected chips ---------- */
.cmp-chips { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.5rem; }
.cmp-chip {
  font-size: 0.95rem; font-weight: 700; color: var(--ink);
  background: var(--surface); border: 1.5px solid var(--border);
  padding: 0.42rem 0.85rem; border-radius: 999px;
  box-shadow: var(--shadow);
}
.cmp-vs { font-size: 0.88rem; font-weight: 800; color: var(--accent); align-self: center; }

/* ---------- Winner Banner ---------- */
.win {
  display: flex; gap: 1.1rem; align-items: flex-start;
  background: var(--good-soft);
  border: 2px solid var(--good);
  border-radius: 16px;
  padding: 1.25rem 1.4rem;
  margin: 0.5rem 0 1.1rem;
  box-shadow: var(--shadow);
}
.win-icon { font-size: 2rem; line-height: 1; }
.win-label { font-size: 0.84rem; font-weight: 800; color: var(--good); text-transform: uppercase; letter-spacing: 0.05em; }
.win-name { font-size: 1.32rem; font-weight: 800; color: var(--ink); margin: 0.15rem 0 0.35rem; }
.win-reason { font-size: 1rem; color: var(--ink-2); margin: 0; line-height: 1.55; }

/* ---------- Score Card ---------- */
.sc-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: var(--radius);
  padding: 1.2rem 1.25rem;
  margin-bottom: 1rem;
  box-shadow: var(--shadow);
  display: flex; flex-direction: column; height: calc(100% - 1rem);
}
.sc-card.top { border: 2px solid var(--good); border-top: 5px solid var(--good); }
.sc-card-head {
  display: flex; justify-content: space-between; align-items: flex-start;
  gap: 0.6rem; padding-bottom: 0.75rem; margin-bottom: 0.85rem;
  border-bottom: 1.5px solid var(--border-light);
}
.sc-card-name { font-size: 1.08rem; font-weight: 800; color: var(--ink); line-height: 1.35; }
.sc-score {
  font-size: 1.7rem; font-weight: 800; color: var(--accent);
  font-variant-numeric: tabular-nums; line-height: 1; white-space: nowrap;
}
.sc-score small { font-size: 0.86rem; font-weight: 600; color: var(--ink-3); }
.bar { margin-bottom: 0.65rem; }
.bar-top { display: flex; justify-content: space-between; font-size: 0.92rem; color: var(--ink-2); margin-bottom: 0.28rem; }
.bar-top b { color: var(--ink); font-weight: 700; font-variant-numeric: tabular-nums; }
.bar-track { height: 9px; background: var(--subtle); border: 1px solid var(--border-light); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; background: var(--accent); border-radius: 999px; }
.pl-title {
  font-size: 0.84rem; font-weight: 800; color: var(--ink);
  text-transform: uppercase; letter-spacing: 0.04em;
  margin: 0.9rem 0 0.4rem;
}
.pl { list-style: none; margin: 0 0 0.9rem; padding: 0; }
.pl li { font-size: 0.94rem; color: var(--ink-2); line-height: 1.5; padding-left: 1.4rem; position: relative; margin-bottom: 0.35rem; }
.pl.pro li::before { content: "✓"; position: absolute; left: 0; color: var(--good); font-weight: 800; }
.pl.con li::before { content: "✕"; position: absolute; left: 0; color: var(--bad); font-weight: 800; }

/* ---------- Spec Comparison Table ---------- */
.st-wrap {
  overflow-x: auto;
  border: 1.5px solid var(--border);
  border-radius: var(--radius);
  background: var(--surface);
  box-shadow: var(--shadow);
  margin-bottom: 1.1rem;
}
table.st { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
table.st th, table.st td { padding: 0.75rem 0.95rem; text-align: left; border-bottom: 1px solid var(--border-light); vertical-align: top; }
table.st thead th { background: var(--subtle); color: var(--ink); font-weight: 800; font-size: 0.95rem; }
table.st tbody th { color: var(--ink-2); font-weight: 700; white-space: nowrap; width: 1%; background: #FAFBFD; }
table.st td { color: var(--ink); font-weight: 500; }
table.st tr:last-child th, table.st tr:last-child td { border-bottom: none; }
table.st td.price { color: var(--price); font-weight: 800; font-variant-numeric: tabular-nums; }

/* ---------- Streamlit Widgets (Rõ viền, chữ to, nổi khối) ---------- */
.stButton > button, .stFormSubmitButton > button {
  border-radius: 12px !important;
  font-weight: 700 !important;
  font-size: 0.98rem !important;
  min-height: 3.1rem !important;
  border: 1.5px solid var(--border) !important;
  background-color: var(--surface) !important;
  color: var(--ink) !important;
  box-shadow: var(--shadow) !important;
}
.stButton > button:hover {
  border-color: var(--accent) !important;
  background-color: var(--accent-soft) !important;
  color: var(--accent) !important;
}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] {
  background-color: var(--accent) !important;
  border-color: var(--accent) !important;
  color: #FFFFFF !important;
}
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button[kind="primary"]:hover {
  background-color: var(--accent-hover) !important;
  border-color: var(--accent-hover) !important;
  color: #FFFFFF !important;
}

/* Chat message & input nổi rõ */
[data-testid="stChatMessage"] {
  background-color: var(--surface) !important;
  border: 1.5px solid var(--border) !important;
  border-radius: 14px !important;
  padding: 1rem 1.15rem !important;
  margin-bottom: 0.75rem !important;
  box-shadow: var(--shadow);
}
[data-testid="stChatMessageContent"] p {
  font-size: 1.02rem !important;
  line-height: 1.65 !important;
  color: var(--ink) !important;
}
[data-testid="stChatInput"] {
  border: 2px solid var(--border) !important;
  border-radius: 14px !important;
  background-color: var(--surface) !important;
  box-shadow: var(--shadow) !important;
}
[data-testid="stChatInput"]:focus-within {
  border-color: var(--accent) !important;
}
</style>
"""


def inject_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
