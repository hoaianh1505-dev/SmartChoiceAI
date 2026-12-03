# -*- coding: utf-8 -*-
"""
Design system cho SmartChoice AI.
Nguyên tắc: nền sáng, phẳng (không gradient), tương phản cao (chuẩn WCAG AA),
chỉ style các khối HTML tự tạo + vài tinh chỉnh nhẹ cho widget Streamlit.
"""

import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap');

:root {
  --bg: #F4F5F7;
  --surface: #FFFFFF;
  --subtle: #F1F3F5;
  --border: #E3E6EA;
  --border-strong: #CDD2D8;
  --ink: #111827;
  --ink-2: #374151;
  --ink-3: #6B7280;
  --accent: #2563EB;
  --accent-hover: #1D4ED8;
  --accent-soft: #EFF4FF;
  --accent-border: #BFD3FE;
  --price: #DC2626;
  --good: #047857;
  --good-soft: #ECFDF5;
  --good-border: #A7F3D0;
  --bad: #B91C1C;
  --radius: 14px;
}

html, body, [class*="css"], .stApp, button, input, textarea, select {
  font-family: 'Be Vietnam Pro', -apple-system, 'Segoe UI', Roboto, sans-serif !important;
}

/* ---------- Khung trang ---------- */
#MainMenu, footer, [data-testid="stDecoration"] { display: none !important; }
.block-container {
  max-width: 1100px !important;
  padding-top: 2.2rem !important;
  padding-bottom: 6rem !important;
}
[data-testid="stSidebar"] { border-right: 1px solid var(--border); }
[data-testid="stSidebar"] .block-container { padding-top: 1.5rem !important; }

/* ---------- Header ---------- */
.sc-header { display: flex; align-items: center; gap: 0.85rem; margin-bottom: 1.1rem; }
.sc-logo {
  width: 44px; height: 44px; border-radius: 12px;
  background: var(--accent); color: #fff;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.35rem; flex-shrink: 0;
}
.sc-title { font-size: 1.45rem; font-weight: 700; color: var(--ink); margin: 0; line-height: 1.2; letter-spacing: -0.01em; }
.sc-desc { font-size: 0.98rem; color: var(--ink-3); margin: 0.15rem 0 0 0; }

/* ---------- Sidebar ---------- */
.sb-brand { font-size: 1.05rem; font-weight: 700; color: var(--ink); }
.sb-sub { font-size: 0.92rem; color: var(--ink-3); margin-bottom: 0.9rem; }
.sb-status {
  display: flex; align-items: center; gap: 0.5rem;
  font-size: 0.94rem; font-weight: 600;
  padding: 0.55rem 0.75rem; border-radius: 10px; margin-bottom: 0.8rem;
}
.sb-status.ok { color: var(--good); background: var(--good-soft); border: 1px solid var(--good-border); }
.sb-status.warn { color: #92400E; background: #FFFBEB; border: 1px solid #FDE68A; }
.sb-dot { width: 8px; height: 8px; border-radius: 50%; background: currentColor; flex-shrink: 0; }
.sb-steps { margin: 0.4rem 0 0 0; padding: 0; list-style: none; counter-reset: s; }
.sb-steps li {
  counter-increment: s; position: relative;
  font-size: 0.94rem; color: var(--ink-2); line-height: 1.45;
  padding: 0 0 0.65rem 2rem;
}
.sb-steps li::before {
  content: counter(s); position: absolute; left: 0; top: -1px;
  width: 1.4rem; height: 1.4rem; border-radius: 50%;
  background: var(--subtle); border: 1px solid var(--border);
  font-size: 0.85rem; font-weight: 700; color: var(--ink-2);
  display: flex; align-items: center; justify-content: center;
}
.sb-label { font-size: 0.85rem; font-weight: 700; color: var(--ink-3); text-transform: uppercase; letter-spacing: 0.05em; margin: 1rem 0 0.5rem; }

/* ---------- Empty state ---------- */
.sc-empty {
  background: var(--surface); border: 1px solid var(--border); border-radius: 18px;
  padding: 2.2rem 1.5rem 1.6rem; text-align: center; margin: 0.6rem 0 1rem;
}
.sc-empty-icon { font-size: 2.2rem; margin-bottom: 0.4rem; }
.sc-empty-title { font-size: 1.3rem; font-weight: 700; color: var(--ink); margin: 0 0 0.35rem; }
.sc-empty-sub { font-size: 1.01rem; color: var(--ink-2); margin: 0 auto; max-width: 560px; line-height: 1.55; }
.sc-hint { font-size: 0.92rem; font-weight: 600; color: var(--ink-3); margin: 0.4rem 0 0.5rem; }

/* ---------- Section ---------- */
.sc-section { display: flex; align-items: center; justify-content: space-between; margin: 1.2rem 0 0.75rem; gap: 0.75rem; }
.sc-section-title { font-size: 1.05rem; font-weight: 700; color: var(--ink); margin: 0; }
.sc-count {
  font-size: 0.9rem; font-weight: 600; color: var(--ink-2);
  background: var(--subtle); border: 1px solid var(--border);
  padding: 0.2rem 0.65rem; border-radius: 999px; white-space: nowrap;
}

/* ---------- Product card ---------- */
.pc {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 1.1rem 1.15rem 1rem; margin-bottom: 0.9rem;
  display: flex; flex-direction: column; height: calc(100% - 0.9rem);
}
.pc.best { border: 2px solid var(--accent); }
.pc-top { display: flex; align-items: center; justify-content: space-between; gap: 0.5rem; margin-bottom: 0.5rem; min-height: 1.5rem; }
.pc-brand { font-size: 0.85rem; font-weight: 700; color: var(--ink-2); text-transform: uppercase; letter-spacing: 0.06em; }
.pc-badge {
  font-size: 0.85rem; font-weight: 700; color: #fff; background: var(--accent);
  padding: 0.2rem 0.6rem; border-radius: 999px; white-space: nowrap;
}
.pc-name { font-size: 1.05rem; font-weight: 700; color: var(--ink); line-height: 1.4; margin: 0 0 0.3rem; }
.pc-price { font-size: 1.25rem; font-weight: 700; color: var(--price); font-variant-numeric: tabular-nums; margin-bottom: 0.7rem; }
.pc-price small { font-size: 0.85rem; font-weight: 500; color: var(--ink-3); margin-left: 0.3rem; }
.pc-specs { list-style: none; margin: 0 0 0.75rem; padding: 0; border-top: 1px solid var(--border); }
.pc-specs li {
  display: flex; justify-content: space-between; gap: 0.75rem;
  font-size: 0.95rem; padding: 0.42rem 0; border-bottom: 1px solid var(--border);
}
.pc-specs li span:first-child { color: var(--ink-3); flex-shrink: 0; }
.pc-specs li span:last-child { color: var(--ink); font-weight: 500; text-align: right; }
.pc-reason {
  font-size: 0.96rem; color: var(--ink-2); line-height: 1.5;
  background: var(--subtle); border-radius: 10px; padding: 0.6rem 0.75rem; margin-bottom: 0.85rem;
}
.pc-reason b { color: var(--ink); }
.pc-links { display: grid; grid-template-columns: repeat(4, 1fr); gap: 0.4rem; margin-top: auto; }
.pc-links.two { grid-template-columns: repeat(2, 1fr); }
.pc-links a {
  display: flex; align-items: center; justify-content: center;
  padding: 0.45rem 0.3rem; border-radius: 9px;
  font-size: 0.9rem; font-weight: 600; white-space: nowrap;
  color: var(--ink) !important; text-decoration: none !important;
  background: var(--surface); border: 1px solid var(--border-strong);
}
.pc-links a:hover { color: var(--accent) !important; border-color: var(--accent); background: var(--accent-soft); }
.pc-links a.primary { color: #fff !important; background: #EE4D2D; border-color: #EE4D2D; }
.pc-links a.primary:hover { color: #fff !important; background: #D73211; border-color: #D73211; }

/* ---------- Compare: selected chips ---------- */
.cmp-chips { display: flex; flex-wrap: wrap; gap: 0.45rem; margin-bottom: 0.4rem; }
.cmp-chip {
  font-size: 0.95rem; font-weight: 600; color: var(--ink);
  background: var(--surface); border: 1px solid var(--border-strong);
  padding: 0.35rem 0.75rem; border-radius: 999px;
}
.cmp-vs { font-size: 0.9rem; font-weight: 700; color: var(--ink-3); align-self: center; }

/* ---------- Winner ---------- */
.win {
  display: flex; gap: 1rem; align-items: flex-start;
  background: var(--good-soft); border: 1px solid var(--good-border); border-radius: 16px;
  padding: 1.1rem 1.25rem; margin: 0.4rem 0 1rem;
}
.win-icon { font-size: 1.8rem; line-height: 1; }
.win-label { font-size: 0.85rem; font-weight: 700; color: var(--good); text-transform: uppercase; letter-spacing: 0.05em; }
.win-name { font-size: 1.2rem; font-weight: 700; color: var(--ink); margin: 0.15rem 0 0.3rem; }
.win-reason { font-size: 0.98rem; color: var(--ink-2); margin: 0; line-height: 1.55; }

/* ---------- Score card ---------- */
.sc-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 1.1rem 1.15rem; margin-bottom: 0.9rem;
  display: flex; flex-direction: column; height: calc(100% - 0.9rem);
}
.sc-card.top { border: 2px solid var(--good); }
.sc-card-head { display: flex; justify-content: space-between; align-items: flex-start; gap: 0.6rem; padding-bottom: 0.7rem; margin-bottom: 0.75rem; border-bottom: 1px solid var(--border); }
.sc-card-name { font-size: 1.04rem; font-weight: 700; color: var(--ink); line-height: 1.4; }
.sc-score { font-size: 1.6rem; font-weight: 700; color: var(--ink); font-variant-numeric: tabular-nums; line-height: 1; white-space: nowrap; }
.sc-score small { font-size: 0.9rem; font-weight: 500; color: var(--ink-3); }
.bar { margin-bottom: 0.55rem; }
.bar-top { display: flex; justify-content: space-between; font-size: 0.92rem; color: var(--ink-2); margin-bottom: 0.25rem; }
.bar-top b { color: var(--ink); font-variant-numeric: tabular-nums; }
.bar-track { height: 7px; background: var(--subtle); border-radius: 999px; overflow: hidden; }
.bar-fill { height: 100%; background: var(--accent); border-radius: 999px; }
.pl-title { font-size: 0.88rem; font-weight: 700; color: var(--ink-3); text-transform: uppercase; letter-spacing: 0.04em; margin: 0.8rem 0 0.35rem; }
.pl { list-style: none; margin: 0 0 0.85rem; padding: 0; }
.pl li { font-size: 0.96rem; color: var(--ink-2); line-height: 1.5; padding-left: 1.3rem; position: relative; margin-bottom: 0.3rem; }
.pl.pro li::before { content: "✓"; position: absolute; left: 0; color: var(--good); font-weight: 700; }
.pl.con li::before { content: "✕"; position: absolute; left: 0; color: var(--bad); font-weight: 700; }

/* ---------- Spec comparison table ---------- */
.st-wrap { overflow-x: auto; border: 1px solid var(--border); border-radius: var(--radius); background: var(--surface); margin-bottom: 1rem; }
table.st { width: 100%; border-collapse: collapse; font-size: 0.97rem; }
table.st th, table.st td { padding: 0.65rem 0.85rem; text-align: left; border-bottom: 1px solid var(--border); vertical-align: top; }
table.st thead th { background: var(--subtle); color: var(--ink); font-weight: 700; font-size: 0.96rem; }
table.st tbody th { color: var(--ink-3); font-weight: 600; white-space: nowrap; width: 1%; }
table.st td { color: var(--ink); }
table.st tr:last-child th, table.st tr:last-child td { border-bottom: none; }
table.st td.price { color: var(--price); font-weight: 700; font-variant-numeric: tabular-nums; }

/* ---------- Widget tinh chỉnh ---------- */
.stButton > button, .stFormSubmitButton > button { border-radius: 10px !important; font-weight: 600 !important; min-height: 2.6rem; }
[data-testid="stChatMessage"] { padding: 0.9rem 0.25rem !important; }
[data-testid="stChatMessageContent"] p { font-size: 1.03rem; line-height: 1.65; }
</style>
"""


def inject_styles() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
