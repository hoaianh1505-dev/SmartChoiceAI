# -*- coding: utf-8 -*-
"""
Design system chuẩn UI/UX Pro Max (E-commerce Clean, Light, Flat - không gradient).
Đã rà soát sạch mọi lỗi CSS thường gặp của Streamlit (BaseWeb input double-border,
specificity nút primary/secondary, overflow card grid, global button color leak).
"""

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap');

:root {
  --bg: #FFFFFF;
  --surface: #FFFFFF;
  --subtle: #F8FAFC;
  --muted-bg: #F1F5F9;
  --border: #E2E8F0;
  --border-strong: #CBD5E1;
  --ink: #0F172A;
  --ink-2: #334155;
  --ink-3: #64748B;
  --cta: #EA580C;
  --cta-hover: #C2410C;
  --cta-soft: #FFF7ED;
  --cta-border: #FB923C;
  --cta-ring: rgba(234, 88, 12, 0.18);
  --trust: #059669;
  --trust-soft: #ECFDF5;
  --trust-border: #A7F3D0;
  --danger: #DC2626;
  --radius: 14px;
}

/* Chỉ đặt font-family ở mức root, KHÔNG ép color lên button/icon mặc định của Streamlit */
html, body, .stApp {
  font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif !important;
  background-color: var(--bg) !important;
  color: var(--ink);
}

h1, h2, h3, .hero-title, .pc-name, .sc-section-title, .win-name, .sb-brand {
  font-family: 'Plus Jakarta Sans', 'Be Vietnam Pro', sans-serif !important;
}

/* ---------- Khung trang (chừa đủ khoảng cho thanh Share của Streamlit Cloud) ---------- */
#MainMenu, footer, [data-testid="stDecoration"] { display: none !important; }
.block-container {
  max-width: 1020px !important;
  padding-top: 4rem !important;
  padding-bottom: 5.5rem !important;
  padding-left: 2rem !important;
  padding-right: 2rem !important;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
  background-color: var(--subtle) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] .block-container {
  padding-top: 1.75rem !important;
  padding-left: 1.25rem !important;
  padding-right: 1.25rem !important;
}
.sb-brand {
  display: flex; align-items: center; gap: 0.65rem;
  font-size: 1.12rem; font-weight: 800; color: var(--ink);
  letter-spacing: -0.02em; margin-bottom: 0.2rem;
}
.sb-logo {
  width: 34px; height: 34px; border-radius: 10px;
  background: var(--cta); color: #FFFFFF;
  display: inline-flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.sb-sub { font-size: 0.84rem; color: var(--ink-3); margin-bottom: 1.1rem; }
.sb-status {
  display: flex; align-items: center; gap: 0.5rem;
  font-size: 0.85rem; font-weight: 600;
  padding: 0.55rem 0.8rem; border-radius: 10px; margin-bottom: 0.9rem;
}
.sb-status.ok { color: var(--trust); background: var(--trust-soft); border: 1px solid var(--trust-border); }
.sb-status.warn { color: #9A3412; background: var(--cta-soft); border: 1px solid var(--cta-border); }
.sb-dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; flex-shrink: 0; }
.sb-steps { margin: 0.35rem 0 0 0; padding: 0; list-style: none; counter-reset: s; }
.sb-steps li {
  counter-increment: s; position: relative;
  font-size: 0.86rem; color: var(--ink-2); line-height: 1.5;
  padding: 0 0 0.65rem 1.9rem;
}
.sb-steps li::before {
  content: counter(s); position: absolute; left: 0; top: 1px;
  width: 1.35rem; height: 1.35rem; border-radius: 50%;
  background: #FFFFFF; border: 1px solid var(--border-strong);
  font-size: 0.75rem; font-weight: 700; color: var(--ink);
  display: flex; align-items: center; justify-content: center;
}

/* ---------- Hero Landing ---------- */
.hero-wrap {
  text-align: center;
  padding: 2rem 1rem 1.2rem 1rem;
  max-width: 720px;
  margin: 0 auto;
}
.hero-kicker {
  display: inline-flex;
  align-items: center;
  gap: 0.42rem;
  font-size: 0.78rem;
  font-weight: 800;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #C2410C;
  background: #FFEDD5;
  border: 1.5px solid var(--cta-border);
  padding: 0.32rem 0.85rem;
  border-radius: 999px;
  margin-bottom: 0.95rem;
}
.hero-title {
  font-size: 2.4rem;
  font-weight: 800;
  color: var(--ink);
  letter-spacing: -0.03em;
  line-height: 1.22;
  margin: 0 0 0.65rem 0;
}
.hero-title .accent-word { color: var(--cta); }
.hero-sub {
  font-size: 1.02rem;
  color: var(--ink-2);
  line-height: 1.6;
  margin: 0;
}

/* Trust Strip */
.trust-strip {
  display: flex;
  justify-content: center;
  flex-wrap: wrap;
  gap: 0.65rem;
  margin: 1rem 0 1.45rem 0;
}
.trust-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.84rem;
  font-weight: 700;
  color: #065F46;
  background: var(--trust-soft);
  border: 1px solid var(--trust-border);
  padding: 0.32rem 0.75rem;
  border-radius: 999px;
}
.trust-item svg { color: var(--trust); flex-shrink: 0; }

.sc-hint {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--ink);
  margin: 0.3rem 0 0.65rem 0;
}

/* ---------- Section Header ---------- */
.sc-section {
  display: flex; align-items: center; justify-content: space-between;
  margin: 1.5rem 0 0.9rem; gap: 0.75rem;
  padding-bottom: 0.55rem;
  border-bottom: 1px solid var(--border);
}
.sc-section-title { font-size: 1.2rem; font-weight: 800; color: var(--ink); margin: 0; letter-spacing: -0.015em; }
.sc-count {
  font-size: 0.82rem; font-weight: 700; color: var(--ink-2);
  background: var(--muted-bg);
  padding: 0.24rem 0.7rem; border-radius: 999px; white-space: nowrap;
}

/* ---------- Product Card (không dùng calc height gây chồng lấn) ---------- */
.pc {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem 1.3rem 1.15rem;
  margin-bottom: 1rem;
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  transition: border-color 180ms ease, box-shadow 180ms ease;
}
.pc:hover {
  border-color: var(--border-strong);
  box-shadow: 0 8px 22px rgba(15, 23, 42, 0.07);
}
.pc.best {
  border: 2px solid var(--trust);
  box-shadow: 0 6px 18px rgba(5, 150, 105, 0.09);
}
.pc-top {
  display: flex; align-items: center; justify-content: space-between;
  gap: 0.5rem; margin-bottom: 0.6rem; min-height: 1.65rem;
}
.pc-brand {
  font-size: 0.75rem; font-weight: 700; color: var(--ink-3);
  background: var(--muted-bg);
  padding: 0.2rem 0.55rem; border-radius: 6px;
  text-transform: uppercase; letter-spacing: 0.05em;
}
.pc-badge {
  display: inline-flex; align-items: center; gap: 0.3rem;
  font-size: 0.75rem; font-weight: 700; color: #FFFFFF; background: var(--trust);
  padding: 0.24rem 0.68rem; border-radius: 999px; white-space: nowrap;
}
.pc-name {
  font-size: 1.12rem; font-weight: 800; color: var(--ink);
  line-height: 1.38; margin: 0 0 0.38rem; letter-spacing: -0.015em;
}
.pc-price {
  font-size: 1.32rem; font-weight: 800; color: var(--cta);
  font-variant-numeric: tabular-nums; margin-bottom: 0.85rem;
}
.pc-price small {
  font-size: 0.78rem; font-weight: 500; color: var(--ink-3); margin-left: 0.35rem;
}
.pc-specs {
  list-style: none; margin: 0 0 0.9rem; padding: 0;
  border-top: 1px solid var(--border);
}
.pc-specs li {
  display: flex; justify-content: space-between; gap: 0.8rem;
  font-size: 0.9rem; padding: 0.46rem 0;
  border-bottom: 1px solid var(--muted-bg);
}
.pc-specs li span:first-child { color: var(--ink-3); font-weight: 500; flex-shrink: 0; }
.pc-specs li span:last-child { color: var(--ink); font-weight: 600; text-align: right; }
.pc-reason {
  font-size: 0.9rem; color: var(--ink-2); line-height: 1.55;
  background: var(--subtle);
  border-left: 3px solid var(--trust);
  border-radius: 0 10px 10px 0;
  padding: 0.65rem 0.85rem;
  margin-bottom: 1rem;
}
.pc-reason b { color: var(--ink); }

/* Link buttons responsive 2x2 trên màn nhỏ, 4 cột gọn trên màn lớn */
.pc-links { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0.4rem; }
.pc-links.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@media (max-width: 1120px) {
  .pc-links { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
.pc-links a {
  display: inline-flex; align-items: center; justify-content: center; gap: 0.25rem;
  min-height: 40px;
  padding: 0.42rem 0.35rem; border-radius: 9px;
  font-size: 0.83rem; font-weight: 700; white-space: nowrap;
  color: var(--ink) !important; text-decoration: none !important;
  background: var(--surface); border: 1px solid var(--border-strong);
  cursor: pointer;
  transition: background-color 150ms ease, border-color 150ms ease, color 150ms ease;
}
.pc-links a:hover {
  color: var(--cta) !important;
  border-color: var(--cta);
  background: var(--cta-soft);
}
.pc-links a.primary {
  color: #FFFFFF !important;
  background: var(--cta);
  border-color: var(--cta);
}
.pc-links a.primary:hover {
  color: #FFFFFF !important;
  background: var(--cta-hover);
  border-color: var(--cta-hover);
}

/* ---------- Compare Chips ---------- */
.cmp-chips { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 0.5rem; }
.cmp-chip {
  font-size: 0.9rem; font-weight: 600; color: var(--ink);
  background: var(--subtle); border: 1px solid var(--border-strong);
  padding: 0.4rem 0.85rem; border-radius: 999px;
}
.cmp-vs { font-size: 0.8rem; font-weight: 800; color: var(--cta); align-self: center; }

/* ---------- Winner Banner ---------- */
.win {
  display: flex; gap: 1rem; align-items: flex-start;
  background: var(--trust-soft);
  border: 1.5px solid var(--trust);
  border-radius: 14px;
  padding: 1.2rem 1.4rem;
  margin: 0.6rem 0 1.15rem;
}
.win-icon {
  width: 44px; height: 44px; border-radius: 12px;
  background: var(--trust); color: #FFFFFF;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.win-label { font-size: 0.78rem; font-weight: 700; color: var(--trust); text-transform: uppercase; letter-spacing: 0.05em; }
.win-name { font-size: 1.25rem; font-weight: 800; color: var(--ink); margin: 0.15rem 0 0.3rem; }
.win-reason { font-size: 0.96rem; color: var(--ink-2); margin: 0; line-height: 1.55; }

/* ---------- Score Card ---------- */
.sc-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  padding: 1.25rem;
  margin-bottom: 1rem;
  display: flex; flex-direction: column;
  box-sizing: border-box;
}
.sc-card.top { border: 2px solid var(--trust); }
.sc-card-head {
  display: flex; justify-content: space-between; align-items: flex-start;
  gap: 0.6rem; padding-bottom: 0.75rem; margin-bottom: 0.85rem;
  border-bottom: 1px solid var(--border);
}
.sc-card-name { font-size: 1.05rem; font-weight: 700; color: var(--ink); line-height: 1.35; }
.sc-score {
  font-size: 1.65rem; font-weight: 800; color: var(--cta);
  font-variant-numeric: tabular-nums; line-height: 1; white-space: nowrap;
}
.sc-score small { font-size: 0.82rem; font-weight: 500; color: var(--ink-3); }
.bar { margin-bottom: 0.62rem; }
.bar-top { display: flex; justify-content: space-between; font-size: 0.88rem; color: var(--ink-2); margin-bottom: 0.26rem; }
.bar-top b { color: var(--ink); font-weight: 700; font-variant-numeric: tabular-nums; }
.bar-track { height: 7px; background: var(--muted-bg); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; background: var(--trust); border-radius: 999px; }
.pl-title {
  font-size: 0.78rem; font-weight: 700; color: var(--ink-3);
  text-transform: uppercase; letter-spacing: 0.05em;
  margin: 0.85rem 0 0.35rem;
}
.pl { list-style: none; margin: 0 0 0.85rem; padding: 0; }
.pl li { font-size: 0.91rem; color: var(--ink-2); line-height: 1.5; padding-left: 1.35rem; position: relative; margin-bottom: 0.3rem; }
.pl.pro li::before { content: "✓"; position: absolute; left: 0; color: var(--trust); font-weight: 800; }
.pl.con li::before { content: "✕"; position: absolute; left: 0; color: var(--danger); font-weight: 800; }

/* ---------- Spec Table ---------- */
.st-wrap {
  overflow-x: auto;
  border: 1px solid var(--border);
  border-radius: var(--radius);
  background: var(--surface);
  margin-bottom: 1.15rem;
}
table.st { width: 100%; border-collapse: collapse; font-size: 0.92rem; }
table.st th, table.st td { padding: 0.75rem 0.95rem; text-align: left; border-bottom: 1px solid var(--muted-bg); vertical-align: top; }
table.st thead th { background: var(--subtle); color: var(--ink); font-weight: 700; }
table.st tbody th { color: var(--ink-3); font-weight: 600; white-space: nowrap; width: 1%; background: #FAFBFD; }
table.st td { color: var(--ink); }
table.st tr:last-child th, table.st tr:last-child td { border-bottom: none; }
table.st td.price { color: var(--cta); font-weight: 800; font-variant-numeric: tabular-nums; }

/* ---------- Streamlit Buttons (tách rõ Secondary vs Primary, không đè nhau) ---------- */
[data-testid="stMain"] .stButton button[data-testid="stBaseButton-secondary"],
[data-testid="stMain"] .stFormSubmitButton button[data-testid="stBaseButton-secondaryFormSubmit"] {
  border-radius: 12px !important;
  font-weight: 700 !important;
  font-size: 0.95rem !important;
  min-height: 48px !important;
  border: 1.5px solid var(--border-strong) !important;
  border-left: 4px solid var(--cta) !important;
  background-color: #FFFBF7 !important;
  color: var(--ink) !important;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04) !important;
  transition: all 150ms ease !important;
}
[data-testid="stMain"] .stButton button[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stMain"] .stFormSubmitButton button[data-testid="stBaseButton-secondaryFormSubmit"]:hover {
  border-color: var(--cta) !important;
  background-color: #FFEDD5 !important;
  color: #9A3412 !important;
}

/* Sidebar secondary buttons */
[data-testid="stSidebar"] .stButton button {
  border-radius: 10px !important;
  font-weight: 600 !important;
  min-height: 44px !important;
  border: 1.5px solid var(--border-strong) !important;
  background-color: #FFFFFF !important;
  color: var(--ink) !important;
}
[data-testid="stSidebar"] .stButton button:hover {
  border-color: var(--cta) !important;
  background-color: var(--cta-soft) !important;
  color: var(--cta) !important;
}

/* Primary CTA Buttons (Cam đậm nổi bật, chữ trắng tuyệt đối) */
.stButton button[data-testid="stBaseButton-primary"],
.stFormSubmitButton button[data-testid="stBaseButton-primaryFormSubmit"] {
  border-radius: 12px !important;
  min-height: 48px !important;
  font-size: 0.98rem !important;
  font-weight: 700 !important;
  background-color: var(--cta) !important;
  border: 1.5px solid var(--cta) !important;
  color: #FFFFFF !important;
  box-shadow: 0 4px 12px rgba(234, 88, 12, 0.26) !important;
  transition: background-color 150ms ease, box-shadow 150ms ease !important;
}
.stButton button[data-testid="stBaseButton-primary"] *,
.stFormSubmitButton button[data-testid="stBaseButton-primaryFormSubmit"] * {
  color: #FFFFFF !important;
}
.stButton button[data-testid="stBaseButton-primary"]:hover,
.stFormSubmitButton button[data-testid="stBaseButton-primaryFormSubmit"]:hover {
  background-color: var(--cta-hover) !important;
  border-color: var(--cta-hover) !important;
  box-shadow: 0 6px 16px rgba(234, 88, 12, 0.34) !important;
}

/* BaseWeb TextInput: style vỏ ngoài [data-baseweb="input"], KHÔNG tạo viền đôi trên <input> */
[data-testid="stTextInput"] [data-baseweb="input"] {
  border-radius: 12px !important;
  border: 1.5px solid var(--border-strong) !important;
  background-color: #FFFFFF !important;
  min-height: 48px !important;
  transition: border-color 150ms ease, box-shadow 150ms ease !important;
}
[data-testid="stTextInput"] [data-baseweb="input"]:focus-within {
  border-color: var(--cta) !important;
  box-shadow: 0 0 0 3px var(--cta-ring) !important;
}
[data-testid="stTextInput"] input {
  border: none !important;
  box-shadow: none !important;
  background: transparent !important;
  font-size: 0.98rem !important;
  color: var(--ink) !important;
}

/* Chat message & Chat input */
[data-testid="stChatMessage"] {
  background-color: var(--subtle) !important;
  border: 1px solid var(--border) !important;
  border-radius: 14px !important;
  padding: 1rem 1.15rem !important;
  margin-bottom: 0.75rem !important;
}
[data-testid="stChatMessageContent"] p {
  font-size: 0.98rem !important;
  line-height: 1.65 !important;
  color: var(--ink) !important;
}
[data-testid="stChatInput"] {
  border: 1.5px solid var(--border-strong) !important;
  border-radius: 14px !important;
  background-color: var(--surface) !important;
}
[data-testid="stChatInput"]:focus-within {
  border-color: var(--cta) !important;
  box-shadow: 0 0 0 3px var(--cta-ring) !important;
}
</style>
"""


def inject_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
