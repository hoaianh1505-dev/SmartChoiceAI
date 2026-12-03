# -*- coding: utf-8 -*-
"""
SmartChoice AI – Trợ lý AI Tư vấn và So sánh Sản phẩm Thực tế
Giao diện Light Mode tối giản, phẳng (không gradient), tối ưu trải nghiệm đọc và mua sắm.
"""

import html
import os
import re
import streamlit as st
from dotenv import load_dotenv

# Nạp biến môi trường từ .env
load_dotenv()

from agents.finder import run_finder_agent, build_product_links
from agents.comparator import run_comparator_agent
from agents.logger import log_agent_event, clear_agent_logs

# ----------------- Cấu hình trang -----------------
st.set_page_config(
    page_title="SmartChoice AI – Trợ Lý Mua Sắm",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------- Design System CSS (Warm Minimalist Light, Flat) -----------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap');

    :root {
        --bg-canvas: #F7F7F5;
        --bg-surface: #FFFFFF;
        --bg-subtle: #F2F2EE;
        --border-subtle: #E6E5E0;
        --border-strong: #D4D3CC;
        --ink-primary: #18181B;
        --ink-secondary: #52525B;
        --ink-muted: #71717A;
        --accent: #0F766E;
        --accent-hover: #115E59;
        --accent-soft: #F0FDFA;
        --accent-border: #99F6E4;
        --amber-text: #B45309;
        --amber-soft: #FFFBEB;
        --amber-border: #FDE68A;
    }

    html, body, [class*="css"] {
        font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--ink-primary) !important;
    }

    /* Đảm bảo độ tương phản cao trên mọi thành phần Streamlit kể cả khi trình duyệt cache dark mode */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background-color: var(--bg-canvas) !important;
        color: var(--ink-primary) !important;
    }
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li,
    [data-testid="stMarkdownContainer"] span,
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li,
    [data-testid="stCaptionContainer"],
    label, .stRadio label span, .stSelectbox label {
        color: var(--ink-primary) !important;
    }
    [data-testid="stCaptionContainer"] {
        color: var(--ink-secondary) !important;
        font-size: 0.85rem !important;
    }
    input, textarea, [data-baseweb="select"] > div {
        background-color: var(--bg-surface) !important;
        color: var(--ink-primary) !important;
        border-color: var(--border-strong) !important;
    }
    input::placeholder, textarea::placeholder {
        color: var(--ink-muted) !important;
    }
    [data-testid="stBottom"], [data-testid="stBottomBlockContainer"] {
        background-color: var(--bg-canvas) !important;
    }
    [data-testid="stChatInput"] {
        background-color: var(--bg-surface) !important;
        border: 1.5px solid var(--border-strong) !important;
        border-radius: 14px !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: var(--accent) !important;
    }
    [data-testid="stChatInput"] textarea {
        color: var(--ink-primary) !important;
        background-color: transparent !important;
    }

    /* Ẩn chrome thừa của Streamlit để giống web app hoàn chỉnh */
    #MainMenu, footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background-color: var(--bg-canvas) !important;
        border-bottom: 1px solid var(--border-subtle);
    }

    /* Khung nội dung căn giữa tối ưu chiều rộng đọc */
    .block-container {
        max-width: 1080px !important;
        padding-top: 1.6rem !important;
        padding-bottom: 5rem !important;
    }

    /* Sidebar gọn gàng */
    [data-testid="stSidebar"] {
        background-color: var(--bg-surface);
        border-right: 1px solid var(--border-subtle);
    }
    .sb-brand {
        font-size: 1.15rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: var(--ink-primary);
        margin-bottom: 0.15rem;
    }
    .sb-sub {
        font-size: 0.82rem;
        color: var(--ink-muted);
        margin-bottom: 1rem;
    }
    .status-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.35rem 0.7rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--accent);
        background-color: var(--accent-soft);
        border: 1px solid var(--accent-border);
        margin-bottom: 0.75rem;
    }
    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background-color: #10B981;
        display: inline-block;
    }

    /* Top Header tinh gọn */
    .topbar {
        display: flex;
        align-items: flex-end;
        justify-content: space-between;
        gap: 1rem;
        flex-wrap: wrap;
        margin-bottom: 1.25rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid var(--border-subtle);
    }
    .topbar-eyebrow {
        font-size: 0.74rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--accent);
        margin-bottom: 0.25rem;
    }
    .topbar-title {
        font-size: 1.75rem;
        font-weight: 800;
        letter-spacing: -0.025em;
        color: var(--ink-primary);
        margin: 0;
        line-height: 1.2;
    }
    .topbar-desc {
        font-size: 0.92rem;
        color: var(--ink-secondary);
        margin: 0.25rem 0 0 0;
    }

    /* Segmented Tab Switcher */
    div[role="radiogroup"] {
        background-color: var(--bg-subtle);
        padding: 0.28rem;
        border-radius: 12px;
        border: 1px solid var(--border-subtle);
        gap: 0.25rem;
        width: fit-content;
    }
    div[role="radiogroup"] > label {
        border-radius: 9px !important;
        padding: 0.42rem 1rem !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        transition: background-color 0.15s ease;
    }
    div[role="radiogroup"] > label[data-checked="true"],
    div[role="radiogroup"] > label:has(input:checked) {
        background-color: var(--bg-surface) !important;
        box-shadow: 0 1px 3px rgba(24, 24, 27, 0.08);
    }

    /* Empty Welcome State */
    .welcome-wrap {
        background-color: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 18px;
        padding: 2rem 1.8rem 1.5rem 1.8rem;
        margin: 0.75rem 0 1.25rem 0;
    }
    .welcome-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: var(--ink-primary);
        letter-spacing: -0.015em;
        margin: 0 0 0.35rem 0;
    }
    .welcome-sub {
        font-size: 0.92rem;
        color: var(--ink-secondary);
        margin: 0 0 1.1rem 0;
    }

    /* Section Header */
    .section-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 1.4rem 0 0.9rem 0;
    }
    .section-title {
        font-size: 1.08rem;
        font-weight: 700;
        color: var(--ink-primary);
        margin: 0;
    }
    .section-count {
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--ink-secondary);
        background-color: var(--bg-subtle);
        padding: 0.22rem 0.65rem;
        border-radius: 999px;
        border: 1px solid var(--border-subtle);
    }

    /* Product Card (Grid 2 cột, sạch sẽ, phẳng) */
    .p-card {
        background-color: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 1.2rem 1.25rem 1rem 1.25rem;
        margin-bottom: 0.45rem;
        transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }
    .p-card:hover {
        border-color: var(--border-strong);
        box-shadow: 0 4px 14px rgba(24, 24, 27, 0.05);
    }
    .p-card-best {
        border: 1.5px solid var(--accent);
        box-shadow: 0 4px 16px rgba(15, 118, 110, 0.08);
    }
    .p-meta-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.5rem;
        margin-bottom: 0.55rem;
    }
    .p-brand {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--ink-secondary);
        background-color: var(--bg-subtle);
        padding: 0.18rem 0.55rem;
        border-radius: 6px;
    }
    .p-best-tag {
        font-size: 0.72rem;
        font-weight: 700;
        color: var(--accent);
        background-color: var(--accent-soft);
        border: 1px solid var(--accent-border);
        padding: 0.18rem 0.6rem;
        border-radius: 999px;
    }
    .p-name {
        font-size: 1.08rem;
        font-weight: 700;
        color: var(--ink-primary);
        line-height: 1.35;
        margin: 0 0 0.45rem 0;
    }
    .p-price {
        font-size: 1.22rem;
        font-weight: 800;
        color: var(--accent);
        font-variant-numeric: tabular-nums;
        margin-bottom: 0.75rem;
    }
    .p-specs-text {
        font-size: 0.88rem;
        color: #3F3F46;
        line-height: 1.55;
        margin-bottom: 0.75rem;
    }
    .p-chips {
        display: flex;
        flex-wrap: wrap;
        gap: 0.4rem;
        margin-bottom: 0.8rem;
    }
    .p-chip {
        font-size: 0.78rem;
        color: var(--ink-primary);
        background-color: var(--bg-subtle);
        border: 1px solid var(--border-subtle);
        padding: 0.24rem 0.6rem;
        border-radius: 7px;
    }
    .p-chip span {
        color: #52525B;
        font-weight: 600;
    }
    .p-reason {
        font-size: 0.87rem;
        color: #134E4A;
        background-color: var(--accent-soft);
        border-left: 3px solid var(--accent);
        padding: 0.6rem 0.8rem;
        border-radius: 0 8px 8px 0;
        line-height: 1.5;
        margin-bottom: 0.9rem;
    }
    .p-links-row {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.4rem;
        padding-top: 0.8rem;
        border-top: 1px solid var(--border-subtle);
    }
    .p-link-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        padding: 0.42rem 0.35rem;
        border-radius: 8px;
        font-size: 0.79rem;
        font-weight: 600;
        color: var(--ink-primary) !important;
        background-color: var(--bg-canvas);
        border: 1px solid var(--border-strong);
        text-decoration: none !important;
        white-space: nowrap;
        transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
    }
    .p-link-btn:hover {
        background-color: var(--accent-soft);
        border-color: var(--accent);
        color: var(--accent) !important;
    }
    .p-links-2col {
        grid-template-columns: repeat(2, 1fr);
    }
    .pc-pro {
        color: #047857;
        font-weight: 700;
        margin-right: 0.25rem;
    }
    .pc-con {
        color: #DC2626;
        font-weight: 700;
        margin-right: 0.25rem;
    }

    /* Chat Message tinh gọn */
    [data-testid="stChatMessage"] {
        background-color: var(--bg-surface) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: 14px !important;
        padding: 0.85rem 1rem !important;
        margin-bottom: 0.6rem !important;
    }

    /* Container viền */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px !important;
        border: 1px solid var(--border-subtle) !important;
        background-color: var(--bg-surface) !important;
    }

    /* Winner Banner & Scorecards Tab 2 */
    .winner-card {
        background-color: var(--accent-soft);
        border: 1.5px solid var(--accent-border);
        border-radius: 16px;
        padding: 1.15rem 1.35rem;
        margin: 1rem 0 1.15rem 0;
    }
    .winner-eyebrow {
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: var(--accent);
        margin-bottom: 0.25rem;
    }
    .winner-name {
        font-size: 1.2rem;
        font-weight: 800;
        color: var(--ink-primary);
        margin-bottom: 0.3rem;
    }
    .winner-reason {
        font-size: 0.9rem;
        color: var(--ink-secondary);
        margin: 0;
        line-height: 1.5;
    }
    .score-card {
        background-color: var(--bg-surface);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 1.15rem 1.2rem;
        margin-bottom: 0.45rem;
    }
    .score-header {
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 0.5rem;
        margin-bottom: 0.75rem;
        padding-bottom: 0.65rem;
        border-bottom: 1px solid var(--border-subtle);
    }
    .score-title {
        font-size: 0.98rem;
        font-weight: 700;
        color: var(--ink-primary);
    }
    .score-val {
        font-size: 1.45rem;
        font-weight: 800;
        color: var(--accent);
        font-variant-numeric: tabular-nums;
        white-space: nowrap;
    }
    .score-val small {
        font-size: 0.78rem;
        font-weight: 600;
        color: var(--ink-muted);
    }
    .bar-row {
        margin-bottom: 0.55rem;
    }
    .bar-label {
        display: flex;
        justify-content: space-between;
        font-size: 0.8rem;
        color: var(--ink-secondary);
        margin-bottom: 0.22rem;
    }
    .bar-track {
        width: 100%;
        height: 6px;
        background-color: var(--bg-subtle);
        border-radius: 999px;
        overflow: hidden;
    }
    .bar-fill {
        height: 100%;
        background-color: var(--accent);
        border-radius: 999px;
    }
    .pc-heading {
        font-size: 0.76rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: var(--ink-muted);
        margin: 0.75rem 0 0.35rem 0;
    }
    .pc-item {
        font-size: 0.84rem;
        color: var(--ink-secondary);
        line-height: 1.45;
        margin-bottom: 0.25rem;
    }

    /* Nút bấm phẳng, sắc nét */
    .stButton > button, .stLinkButton > a {
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 0.86rem !important;
        transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease !important;
    }
    .stButton > button[kind="secondary"] {
        background-color: var(--bg-surface) !important;
        border: 1px solid var(--border-subtle) !important;
        color: var(--ink-primary) !important;
    }
    .stButton > button[kind="secondary"]:hover {
        background-color: var(--bg-subtle) !important;
        border-color: var(--border-strong) !important;
    }
    .stButton > button[kind="primary"] {
        background-color: var(--accent) !important;
        color: #FFFFFF !important;
        border: none !important;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: var(--accent-hover) !important;
    }
    .stLinkButton > a {
        background-color: var(--bg-surface) !important;
        border: 1px solid var(--border-subtle) !important;
        color: var(--ink-primary) !important;
        padding: 0.38rem 0.6rem !important;
        font-size: 0.82rem !important;
    }
    .stLinkButton > a:hover {
        border-color: var(--accent) !important;
        background-color: var(--accent-soft) !important;
        color: var(--accent) !important;
    }
</style>
""", unsafe_allow_html=True)


def safe_parse_score(val, default: int = 75) -> int:
    """Chuyển đổi điểm số an toàn về số nguyên 0-100"""
    try:
        if isinstance(val, (int, float)):
            return max(0, min(100, int(round(val))))
        nums = re.findall(r"\d+", str(val))
        if nums:
            return max(0, min(100, int(nums[0])))
    except Exception:
        pass
    return default


def render_product_card(p: dict, best_name: str = None):
    """Hiển thị một thẻ sản phẩm tối giản kèm 4 link tìm mua"""
    p_name = p.get("name", "")
    is_best = p.get("is_best_pick", False) or (best_name and str(best_name).lower() in p_name.lower())
    card_cls = "p-card p-card-best" if is_best else "p-card"

    brand_val = str(p.get("brand", "")).strip()
    brand_html = f'<span class="p-brand">{html.escape(brand_val)}</span>' if brand_val else '<span></span>'
    best_html = '<span class="p-best-tag">Đề xuất số 1</span>' if is_best else ""

    price = p.get("price_vnd", 0)
    if isinstance(price, (int, float)) and price > 0:
        price_str = f"{int(price):,} ₫"
    elif price:
        price_str = html.escape(str(price))
    else:
        price_str = "Liên hệ"

    specs_text = html.escape(str(p.get("highlight_specs") or ""))
    specs_html = f'<div class="p-specs-text">{specs_text}</div>' if specs_text else ""

    specs_dict = p.get("specifications", {})
    chips_html = ""
    if isinstance(specs_dict, dict) and specs_dict:
        chips = "".join(
            f'<span class="p-chip"><span>{html.escape(str(k))}:</span> {html.escape(str(v))}</span>'
            for k, v in list(specs_dict.items())[:4]
        )
        chips_html = f'<div class="p-chips">{chips}</div>'

    reason_text = p.get("reason", "")
    reason_html = f'<div class="p-reason">{html.escape(str(reason_text))}</div>' if reason_text else ""

    links = p.get("product_links") or build_product_links(p_name)
    links_html = ""
    if links:
        links_html = (
            '<div class="p-links-row">'
            f'<a class="p-link-btn" href="{html.escape(links["shopee"])}" target="_blank" rel="noopener noreferrer">Shopee ↗</a>'
            f'<a class="p-link-btn" href="{html.escape(links["lazada"])}" target="_blank" rel="noopener noreferrer">Lazada ↗</a>'
            f'<a class="p-link-btn" href="{html.escape(links["tiki"])}" target="_blank" rel="noopener noreferrer">Tiki ↗</a>'
            f'<a class="p-link-btn" href="{html.escape(links["google_shopping"])}" target="_blank" rel="noopener noreferrer">Google ↗</a>'
            '</div>'
        )

    st.markdown(
        f"""
        <div class="{card_cls}">
            <div class="p-meta-row">{brand_html}{best_html}</div>
            <div class="p-name">{html.escape(p_name)}</div>
            <div class="p-price">{price_str}</div>
            {specs_html}
            {chips_html}
            {reason_html}
            {links_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


# ----------------- Khởi tạo Session State -----------------
def init_session_state():
    defaults = {
        "chat_history_finder": [],
        "chat_history_comparator": [],
        "last_finder_result": None,
        "transferred_products": None,
        "transferred_user_query": "",
        "last_comparator_result": None,
        "active_tab_index": 0,
        "pending_finder_query": None,
        "pending_comparator_query": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_session_state()


# ----------------- Thanh Bên (Sidebar) -----------------
with st.sidebar:
    st.markdown('<div class="sb-brand">SmartChoice AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="sb-sub">Trợ lý tư vấn & so sánh mua sắm</div>', unsafe_allow_html=True)

    effective_api_key = os.getenv("GEMINI_API_KEY", "")
    if not effective_api_key:
        try:
            effective_api_key = st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            effective_api_key = ""

    if effective_api_key:
        st.markdown(
            '<div class="status-pill"><span class="status-dot"></span>Gemini Live sẵn sàng</div>',
            unsafe_allow_html=True,
        )
    else:
        api_key_input = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Dán API key của bạn...",
            help="Lấy API Key miễn phí tại https://aistudio.google.com/app/apikey",
        )
        if api_key_input:
            effective_api_key = api_key_input
            st.markdown(
                '<div class="status-pill"><span class="status-dot"></span>Đã kết nối API</div>',
                unsafe_allow_html=True,
            )

    selected_model = st.selectbox(
        "Mô hình AI",
        options=["gemini-2.5-flash-lite", "gemini-2.5-flash"],
        index=0,
    )

    st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
    if st.button("Cuộc trò chuyện mới", use_container_width=True):
        st.session_state.chat_history_finder = []
        st.session_state.chat_history_comparator = []
        st.session_state.last_finder_result = None
        st.session_state.transferred_products = None
        st.session_state.transferred_user_query = ""
        st.session_state.last_comparator_result = None
        st.session_state.active_tab_index = 0
        st.session_state.pending_finder_query = None
        st.session_state.pending_comparator_query = None
        clear_agent_logs()
        st.rerun()


# ----------------- Top Header -----------------
st.markdown("""
<div class="topbar">
    <div>
        <div class="topbar-eyebrow">Multi-Agent Shopping Advisor</div>
        <h1 class="topbar-title">SmartChoice AI</h1>
        <p class="topbar-desc">Tìm đúng sản phẩm theo ngân sách, xem link mua nhanh và so sánh chi tiết.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# ----------------- Điều Hướng Tab -----------------
tab_labels = [
    "1. Tìm & Gợi Ý Sản Phẩm",
    "2. So Sánh & Chấm Điểm",
]

current_tab = st.radio(
    "Chọn chế độ",
    options=tab_labels,
    index=st.session_state.active_tab_index,
    horizontal=True,
    label_visibility="collapsed",
)
selected_tab_idx = tab_labels.index(current_tab)
if selected_tab_idx != st.session_state.active_tab_index:
    st.session_state.active_tab_index = selected_tab_idx


# ==============================================================================
# TAB 1: CHAT & TÌM KIẾM SẢN PHẨM (AGENT 1)
# ==============================================================================
if st.session_state.active_tab_index == 0:
    # Thanh chat cố định ở đáy màn hình
    chat_bar_input = st.chat_input("Mô tả sản phẩm bạn cần tìm hoặc hỏi tiếp về các mẫu trên...")

    btn_send = False
    user_form_text = ""

    # Khi chưa có hội thoại: hiển thị Welcome Search Card gọn gàng
    if not st.session_state.chat_history_finder:
        st.markdown("""
        <div class="welcome-wrap">
            <div class="welcome-title">Bạn đang muốn tìm mua gì hôm nay?</div>
            <p class="welcome-sub">Nhập nhu cầu, ngân sách hoặc mục đích sử dụng — AI sẽ lọc ra các lựa chọn tốt nhất kèm link mua trực tiếp.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("finder_top_form", clear_on_submit=True):
            col_in1, col_in2 = st.columns([5, 1])
            with col_in1:
                user_form_text = st.text_input(
                    "Nhập nhu cầu",
                    placeholder="Ví dụ: Laptop lập trình và chơi game nhẹ tầm 18 triệu...",
                    label_visibility="collapsed",
                    key="finder_text_input_field",
                )
            with col_in2:
                btn_send = st.form_submit_button("Tìm ngay", type="primary", use_container_width=True)

        st.caption("Gợi ý nhanh:")
        q1, q2, q3, q4 = st.columns(4)
        with q1:
            if st.button("Chuột công thái học < 1tr", use_container_width=True):
                st.session_state.pending_finder_query = "Tôi cần tìm chuột công thái học không dây làm việc văn phòng giá dưới 1 triệu."
                st.rerun()
        with q2:
            if st.button("Laptop code & game 18tr", use_container_width=True):
                st.session_state.pending_finder_query = "Tôi có 18 triệu, tư vấn cho tôi laptop học lập trình và chơi game nhẹ."
                st.rerun()
        with q3:
            if st.button("iPhone vs Samsung 20tr", use_container_width=True):
                st.session_state.pending_finder_query = "Tầm 20 triệu nên chọn iPhone hay Samsung nào chụp ảnh đẹp và giữ giá?"
                st.rerun()
        with q4:
            if st.button("Phím cơ văn phòng 1.5tr", use_container_width=True):
                st.session_state.pending_finder_query = "Tìm cho tôi bàn phím cơ không dây gõ êm cho văn phòng giá tầm 1.5 triệu."
                st.rerun()

    # Xử lý truy vấn
    trigger_query = None
    if st.session_state.pending_finder_query:
        trigger_query = st.session_state.pending_finder_query
        st.session_state.pending_finder_query = None
    elif btn_send and user_form_text and user_form_text.strip():
        trigger_query = user_form_text.strip()
    elif chat_bar_input and chat_bar_input.strip():
        trigger_query = chat_bar_input.strip()

    if trigger_query:
        st.session_state.chat_history_finder.append({"role": "user", "content": trigger_query})

        with st.spinner("Đang phân tích nhu cầu và tìm sản phẩm phù hợp..."):
            res = run_finder_agent(
                user_query=trigger_query,
                chat_history=st.session_state.chat_history_finder[:-1],
                api_key=effective_api_key,
                model_name=selected_model,
            )

        if res["success"]:
            data = res["data"]
            reply_text = data.get("reply_text", "")
            st.session_state.chat_history_finder.append({"role": "assistant", "content": reply_text})
            if data.get("recommended_products"):
                st.session_state.last_finder_result = data
            st.rerun()
        else:
            error_text = f"Không thể lấy đề xuất: {res.get('error', 'Vui lòng thử lại.')}"
            st.session_state.chat_history_finder.append({"role": "assistant", "content": error_text})
            st.rerun()

    # Hiển thị lịch sử chat
    if st.session_state.chat_history_finder:
        st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
        for msg in st.session_state.chat_history_finder:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

    # Hiển thị lưới 2 cột các thẻ sản phẩm gợi ý
    finder_data = st.session_state.last_finder_result
    if finder_data and finder_data.get("recommended_products"):
        prods = finder_data["recommended_products"]
        best_name = finder_data.get("best_pick_name")

        st.markdown(
            f"""
            <div class="section-head">
                <h3 class="section-title">Sản phẩm gợi ý cho bạn</h3>
                <span class="section-count">{len(prods)} lựa chọn</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Render dạng lưới 2 cột đều, thoáng
        for idx in range(0, len(prods), 2):
            row_cols = st.columns(2, gap="medium")
            with row_cols[0]:
                render_product_card(prods[idx], best_name=best_name)
            if idx + 1 < len(prods):
                with row_cols[1]:
                    render_product_card(prods[idx + 1], best_name=best_name)

        if st.button("So sánh chi tiết các sản phẩm này →", type="primary", use_container_width=True):
            st.session_state.transferred_products = prods
            st.session_state.transferred_user_query = trigger_query or "So sánh các sản phẩm được đề xuất"
            log_agent_event(
                agent_name="Hệ Thống Phối Hợp",
                task="Chuyển dữ liệu sang Agent 2",
                input_data={"products_count": len(prods)},
                output_data={"names": [p.get("name") for p in prods]},
                status="SUCCESS",
            )
            st.session_state.active_tab_index = 1
            st.rerun()


# ==============================================================================
# TAB 2: SO SÁNH & CHẤM ĐIỂM (AGENT 2)
# ==============================================================================
else:
    transferred = st.session_state.transferred_products
    chat_bar_comp = st.chat_input("Nhập câu hỏi so sánh hoặc tên 2–3 sản phẩm cần đối chiếu...")

    if not transferred:
        st.markdown("""
        <div class="welcome-wrap">
            <div class="welcome-title">So sánh đối đầu trực tiếp</div>
            <p class="welcome-sub">Nhập tên 2–3 sản phẩm bất kỳ để AI đối chiếu thông số, chỉ ra ưu/nhược điểm và chấm điểm thang 100.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("direct_compare_form", clear_on_submit=True):
            col_d1, col_d2 = st.columns([5, 1])
            with col_d1:
                direct_input = st.text_input(
                    "Sản phẩm so sánh",
                    placeholder="Ví dụ: iPhone 15 Pro Max và Samsung Galaxy S24 Ultra...",
                    label_visibility="collapsed",
                )
            with col_d2:
                btn_direct = st.form_submit_button("So sánh", type="primary", use_container_width=True)

        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("← Quay lại tìm sản phẩm", use_container_width=True):
                st.session_state.active_tab_index = 0
                st.rerun()
        with col_btn2:
            if st.button("Thử mẫu: iPhone 15 vs Samsung S24", use_container_width=True):
                st.session_state.pending_comparator_query = "So sánh iPhone 15 và Samsung Galaxy S24"
                st.rerun()

        trigger_direct = (
            st.session_state.pending_comparator_query
            or (btn_direct and direct_input and direct_input.strip())
            or (chat_bar_comp and chat_bar_comp.strip())
        )
        if trigger_direct:
            st.session_state.pending_comparator_query = None
            st.session_state.chat_history_comparator.append({"role": "user", "content": trigger_direct})

            with st.spinner("Đang thu thập thông số các sản phẩm để so sánh..."):
                f_res = run_finder_agent(
                    user_query=f"Tìm thông số chi tiết của: {trigger_direct}",
                    chat_history=[],
                    api_key=effective_api_key,
                    model_name=selected_model,
                )
                if f_res["success"] and f_res["data"].get("recommended_products"):
                    st.session_state.transferred_products = f_res["data"]["recommended_products"]
                    st.session_state.transferred_user_query = trigger_direct
                    st.rerun()
                else:
                    st.warning("Không tìm thấy thông tin sản phẩm. Vui lòng thử lại với tên cụ thể hơn.")

    else:
        st.markdown(
            f"""
            <div class="section-head">
                <h3 class="section-title">Bảng đối chiếu thông số</h3>
                <span class="section-count">{len(transferred)} sản phẩm</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        table_rows = []
        for p in transferred:
            price_val = p.get("price_vnd", 0)
            price_str = f"{int(price_val):,} ₫" if isinstance(price_val, (int, float)) and price_val > 0 else str(price_val)
            p_links = p.get("product_links") or build_product_links(p.get("name", ""))
            row = {
                "Sản phẩm": p.get("name"),
                "Giá ước tính": price_str,
                "Link mua": p_links.get("shopee", ""),
                "Thông số nổi bật": p.get("highlight_specs", ""),
            }
            specs = p.get("specifications", {})
            if isinstance(specs, dict):
                for k, v in specs.items():
                    row[k] = v
            table_rows.append(row)

        st.dataframe(
            table_rows,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Link mua": st.column_config.LinkColumn(
                    "Link mua",
                    display_text="Xem trên Shopee ↗",
                )
            },
        )

        # Hàng nút hỏi nhanh gọn gàng (1 hàng duy nhất, không lặp ô nhập liệu)
        st.markdown("<div style='height:0.5rem;'></div>", unsafe_allow_html=True)
        sc1, sc2, sc3, sc4 = st.columns(4)
        with sc1:
            if st.button("Chấm điểm toàn diện", type="primary", use_container_width=True):
                st.session_state.pending_comparator_query = "So sánh đối đầu toàn diện các sản phẩm này, chỉ ra điểm hơn kém và chấm điểm thang 100."
                st.rerun()
        with sc2:
            if st.button("Máy nào mạnh nhất?", use_container_width=True):
                st.session_state.pending_comparator_query = "Trong các sản phẩm này, con nào có hiệu năng mạnh nhất?"
                st.rerun()
        with sc3:
            if st.button("So sánh pin & độ bền", use_container_width=True):
                st.session_state.pending_comparator_query = "So sánh chi tiết về thời lượng pin và độ bền của các sản phẩm này."
                st.rerun()
        with sc4:
            if st.button("Đáng tiền nhất (P/P)?", use_container_width=True):
                st.session_state.pending_comparator_query = "Xét trên tỷ lệ hiệu năng trên giá tiền (P/P), con nào đáng mua nhất?"
                st.rerun()

        trigger_comp = (
            st.session_state.pending_comparator_query
            or (chat_bar_comp and chat_bar_comp.strip())
        )

        if trigger_comp:
            st.session_state.pending_comparator_query = None
            st.session_state.chat_history_comparator.append({"role": "user", "content": trigger_comp})

            with st.spinner("Đang phân tích đối đầu và chấm điểm..."):
                res2 = run_comparator_agent(
                    products_list=transferred,
                    user_query=trigger_comp,
                    original_intent=st.session_state.transferred_user_query,
                    chat_history=st.session_state.chat_history_comparator[:-1],
                    api_key=effective_api_key,
                    model_name=selected_model,
                )

            if res2["success"]:
                comp_data = res2["data"]
                st.session_state.last_comparator_result = comp_data
                reply_text = comp_data.get("reply_text") or comp_data.get("chat_response") or "Đã hoàn thành so sánh đối đầu."
                st.session_state.chat_history_comparator.append({"role": "assistant", "content": reply_text})
                st.rerun()
            else:
                error_text = f"Không thể so sánh: {res2.get('error', 'Vui lòng thử lại.')}"
                st.session_state.chat_history_comparator.append({"role": "assistant", "content": error_text})
                st.rerun()

        # Lịch sử hỏi đáp so sánh
        if st.session_state.chat_history_comparator:
            st.markdown("<div style='height:0.6rem;'></div>", unsafe_allow_html=True)
            for msg in st.session_state.chat_history_comparator:
                with st.chat_message(msg["role"]):
                    st.write(msg["content"])

        # Kết quả chấm điểm & Winner
        comp_res = st.session_state.last_comparator_result
        if comp_res:
            winner_name = comp_res.get("winner_name")
            winner_reason = comp_res.get("winner_reason")
            if winner_name:
                st.markdown(
                    f"""
                    <div class="winner-card">
                        <div class="winner-eyebrow">Lựa chọn đáng mua nhất</div>
                        <div class="winner-name">{html.escape(str(winner_name))}</div>
                        <p class="winner-reason">{html.escape(str(winner_reason or ''))}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            items = comp_res.get("rankings") or comp_res.get("comparison_items", [])
            if items:
                cols_score = st.columns(min(len(items), 3), gap="medium")
                for i, it in enumerate(items):
                    with cols_score[i % len(cols_score)]:
                        raw_sc = it.get("suitability_score") or it.get("overall_score", 80)
                        overall_sc = safe_parse_score(raw_sc)

                        bars_html = ""
                        scores_dict = it.get("criteria_scores", {})
                        if isinstance(scores_dict, dict) and scores_dict:
                            for crit, raw_val in scores_dict.items():
                                sc_val = safe_parse_score(raw_val)
                                crit_name = html.escape(str(crit).replace("_", " "))
                                bars_html += f"""
                                <div class="bar-row">
                                    <div class="bar-label"><span>{crit_name}</span><b>{sc_val}</b></div>
                                    <div class="bar-track"><div class="bar-fill" style="width:{sc_val}%;"></div></div>
                                </div>
                                """

                        pros_html = "".join(
                            f'<div class="pc-item"><span class="pc-pro">+</span>{html.escape(str(pro))}</div>'
                            for pro in it.get("pros", [])
                        )
                        cons_html = "".join(
                            f'<div class="pc-item"><span class="pc-con">−</span>{html.escape(str(con))}</div>'
                            for con in it.get("cons", [])
                        )

                        it_links = build_product_links(it.get("name", ""))
                        it_links_html = ""
                        if it_links:
                            it_links_html = (
                                '<div class="p-links-row p-links-2col" style="margin-top:0.85rem;">'
                                f'<a class="p-link-btn" href="{html.escape(it_links["shopee"])}" target="_blank" rel="noopener noreferrer">Shopee ↗</a>'
                                f'<a class="p-link-btn" href="{html.escape(it_links["google_shopping"])}" target="_blank" rel="noopener noreferrer">Google ↗</a>'
                                '</div>'
                            )

                        st.markdown(
                            f"""
                            <div class="score-card">
                                <div class="score-header">
                                    <div class="score-title">{html.escape(str(it.get('name', '')))}</div>
                                    <div class="score-val">{overall_sc}<small>/100</small></div>
                                </div>
                                {bars_html}
                                <div class="pc-heading">Ưu điểm</div>
                                {pros_html}
                                <div class="pc-heading">Nhược điểm</div>
                                {cons_html}
                                {it_links_html}
                            </div>
                            """,
                            unsafe_allow_html=True,
                        )
