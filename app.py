# -*- coding: utf-8 -*-
"""
SmartChoice AI – Trợ lý mua sắm Multi-Agent (Gemini).
Luồng UX:
  1. Tìm sản phẩm: chat mô tả nhu cầu -> nhận thẻ sản phẩm (kèm link mua) ngay trong hội thoại.
  2. Chọn 2–4 mẫu -> So sánh: tự động chấm điểm, chỉ ra mẫu nên mua, bảng thông số dọc, hỏi đáp thêm.
"""

import os

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from agents.finder import run_finder_agent
from agents.comparator import run_comparator_agent
from agents.logger import log_agent_event, clear_agent_logs
from ui.styles import inject_styles
from ui import components as ui

st.set_page_config(
    page_title="SmartChoice AI – Trợ lý mua sắm",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_styles()

PAGE_FIND = "🔍  Tìm sản phẩm"
PAGE_COMPARE = "⚖️  So sánh"
AUTO_COMPARE_PROMPT = "So sánh đối đầu toàn diện các sản phẩm này, chỉ ra điểm hơn kém và chấm điểm thang 100."

SUGGESTIONS = [
    ("💻 Laptop code & game nhẹ ~18 triệu", "Tôi có 18 triệu, tư vấn laptop học lập trình và chơi game nhẹ."),
    ("📱 Điện thoại chụp ảnh đẹp ~20 triệu", "Tầm 20 triệu nên mua điện thoại nào chụp ảnh đẹp và giữ giá?"),
    ("🎧 Tai nghe chống ồn dưới 3 triệu", "Tìm tai nghe không dây chống ồn tốt giá dưới 3 triệu."),
    ("🖱️ Chuột công thái học dưới 1 triệu", "Tìm chuột công thái học không dây cho văn phòng giá dưới 1 triệu."),
]
QUICK_QUESTIONS = [
    ("⚡ Máy nào mạnh nhất?", "Trong các sản phẩm này, mẫu nào có hiệu năng mạnh nhất? Giải thích ngắn gọn."),
    ("🔋 Pin & độ bền", "So sánh thời lượng pin và độ bền của các sản phẩm này."),
    ("💰 Đáng tiền nhất?", "Xét tỷ lệ hiệu năng trên giá (P/P), mẫu nào đáng mua nhất?"),
]


# ============================== STATE ==============================
DEFAULT_STATE = {
    "nav": PAGE_FIND,
    "page": PAGE_FIND,
    "finder_msgs": [],          # [{role, content, products?, best_name?}]
    "pending_find": None,
    "compare_products": [],
    "compare_intent": "",
    "compare_result": None,
    "compare_summary": "",
    "compare_msgs": [],         # hỏi đáp thêm của người dùng
    "pending_compare": None,
    "pending_compare_fetch": None,
}
for _k, _v in DEFAULT_STATE.items():
    if _k not in st.session_state:
        st.session_state[_k] = list(_v) if isinstance(_v, list) else _v


# ============================== CALLBACKS ==============================
def go_to(page: str) -> None:
    st.session_state.nav = page
    st.session_state.page = page


def on_nav_change() -> None:
    # segmented_control cho phép bỏ chọn -> giữ nguyên trang hiện tại
    if st.session_state.nav is None:
        st.session_state.nav = st.session_state.page
    else:
        st.session_state.page = st.session_state.nav


def ask_finder(query: str) -> None:
    st.session_state.pending_find = query


def ask_compare(query: str) -> None:
    st.session_state.pending_compare = query


def reset_compare() -> None:
    st.session_state.compare_products = []
    st.session_state.compare_intent = ""
    st.session_state.compare_result = None
    st.session_state.compare_summary = ""
    st.session_state.compare_msgs = []
    st.session_state.pending_compare = None


def start_compare(products: list, intent: str) -> None:
    reset_compare()
    st.session_state.compare_products = products
    st.session_state.compare_intent = intent
    st.session_state.pending_compare = AUTO_COMPARE_PROMPT
    log_agent_event(
        agent_name="Hệ Thống Phối Hợp",
        task="Chuyển dữ liệu sang Agent 2",
        input_data={"products_count": len(products)},
        output_data={"names": [p.get("name") for p in products]},
        status="SUCCESS",
    )
    go_to(PAGE_COMPARE)


def compare_selected(products: list, intent: str) -> None:
    picked = st.session_state.get("compare_pick") or []
    chosen = [products[i] for i in picked if 0 <= i < len(products)]
    if len(chosen) >= 2:
        start_compare(chosen, intent)


def new_conversation() -> None:
    for k, v in DEFAULT_STATE.items():
        st.session_state[k] = list(v) if isinstance(v, list) else v
    clear_agent_logs()


# ============================== SIDEBAR ==============================
with st.sidebar:
    ui.sidebar_brand()

    api_key = os.getenv("GEMINI_API_KEY", "")
    if not api_key:
        try:
            api_key = st.secrets.get("GEMINI_API_KEY", "")
        except Exception:
            api_key = ""

    if api_key:
        ui.sidebar_status(True, "Gemini đã kết nối")
    else:
        ui.sidebar_status(False, "Chưa có API key")
        typed_key = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Dán API key vào đây",
            help="Lấy miễn phí tại https://aistudio.google.com/app/apikey",
        )
        if typed_key:
            api_key = typed_key.strip()

    model = st.selectbox(
        "Mô hình AI",
        ["gemini-2.5-flash-lite", "gemini-2.5-flash"],
        help="Flash-Lite nhanh & tiết kiệm quota; Flash trả lời kỹ hơn.",
    )
    st.button("＋ Cuộc trò chuyện mới", on_click=new_conversation, use_container_width=True)

    ui.sidebar_label("Cách dùng")
    ui.sidebar_steps()


# ============================== HEADER + NAV ==============================
ui.header()
st.segmented_control(
    "Điều hướng",
    options=[PAGE_FIND, PAGE_COMPARE],
    key="nav",
    on_change=on_nav_change,
    label_visibility="collapsed",
)
st.write("")


# ============================== TRANG 1: TÌM SẢN PHẨM ==============================
def page_find() -> None:
    prompt = st.chat_input("Bạn muốn mua gì? Ví dụ: laptop mỏng nhẹ pin trâu dưới 20 triệu...")
    query = st.session_state.pending_find or (prompt.strip() if prompt and prompt.strip() else None)
    st.session_state.pending_find = None
    msgs = st.session_state.finder_msgs

    # ---- Màn hình chào ----
    if not msgs and not query:
        ui.empty_state(
            "🛒",
            "Hôm nay bạn muốn mua gì?",
            "Mô tả nhu cầu, ngân sách và mục đích sử dụng. AI sẽ chọn ra những mẫu đáng mua nhất kèm link Shopee, Lazada, Tiki.",
        )
        ui.hint("Thử nhanh một gợi ý:")
        cols = st.columns(2, gap="small")
        for i, (label, q) in enumerate(SUGGESTIONS):
            cols[i % 2].button(label, on_click=ask_finder, args=(q,), use_container_width=True, key=f"sg_{i}")
        return

    # ---- Lịch sử hội thoại ----
    last_prod_idx = max((i for i, m in enumerate(msgs) if m.get("products")), default=-1)
    for i, m in enumerate(msgs):
        with st.chat_message(m["role"], avatar="🧑" if m["role"] == "user" else "🛍️"):
            if m.get("content"):
                st.markdown(m["content"])
            prods = m.get("products") or []
            if prods:
                if i == last_prod_idx:
                    ui.section("Sản phẩm gợi ý", f"{len(prods)} lựa chọn")
                    ui.product_grid(prods, m.get("best_name"))
                else:
                    with st.expander(f"Xem lại {len(prods)} sản phẩm đã gợi ý"):
                        ui.product_grid(prods, m.get("best_name"))

    # ---- Xử lý câu hỏi mới ----
    if query:
        msgs.append({"role": "user", "content": query})
        with st.chat_message("user", avatar="🧑"):
            st.markdown(query)
        with st.chat_message("assistant", avatar="🛍️"):
            with st.spinner("Đang phân tích nhu cầu và chọn sản phẩm phù hợp..."):
                history = [{"role": x["role"], "content": x.get("content", "")} for x in msgs[:-1]]
                res = run_finder_agent(query, chat_history=history, api_key=api_key, model_name=model)
        if res.get("success") and res.get("data"):
            data = res["data"]
            msgs.append({
                "role": "assistant",
                "content": data.get("reply_text", ""),
                "products": data.get("recommended_products") or [],
                "best_name": data.get("best_pick_name"),
                "query": query,
            })
        else:
            msgs.append({"role": "assistant", "content": f"⚠️ Không lấy được gợi ý: {res.get('error', 'vui lòng thử lại.')}"})
        st.rerun()

    # ---- Bảng chọn để so sánh ----
    if last_prod_idx >= 0:
        last = msgs[last_prod_idx]
        prods = last["products"]
        if len(prods) >= 2:
            with st.container(border=True):
                st.markdown("**⚖️ So sánh chi tiết**  \nChọn 2–4 mẫu bạn đang phân vân để AI chấm điểm và chỉ ra mẫu nên mua.")
                c1, c2 = st.columns([3, 1], vertical_alignment="bottom")
                with c1:
                    st.multiselect(
                        "Mẫu cần so sánh",
                        options=list(range(len(prods))),
                        default=list(range(min(3, len(prods)))),
                        format_func=lambda i: prods[i].get("name", f"Sản phẩm {i + 1}"),
                        max_selections=4,
                        key="compare_pick",
                        label_visibility="collapsed",
                    )
                picked = st.session_state.get("compare_pick") or []
                with c2:
                    st.button(
                        f"So sánh {len(picked)} mẫu →",
                        type="primary",
                        use_container_width=True,
                        disabled=len(picked) < 2,
                        on_click=compare_selected,
                        args=(prods, last.get("query", "")),
                    )


# ============================== TRANG 2: SO SÁNH ==============================
def run_compare_query(query: str) -> None:
    is_auto = query == AUTO_COMPARE_PROMPT
    if not is_auto:
        st.session_state.compare_msgs.append({"role": "user", "content": query})
    with st.spinner("Đang đối chiếu thông số và chấm điểm..."):
        history = [] if is_auto else st.session_state.compare_msgs[:-1]
        res = run_comparator_agent(
            products_list=st.session_state.compare_products,
            user_query=query,
            original_intent=st.session_state.compare_intent,
            chat_history=history,
            api_key=api_key,
            model_name=model,
        )
    if res.get("success") and res.get("data"):
        data = res["data"]
        reply = data.get("chat_response") or data.get("reply_text") or ""
        if data.get("rankings") or data.get("comparison_items"):
            st.session_state.compare_result = data
        if is_auto:
            st.session_state.compare_summary = reply
        else:
            st.session_state.compare_msgs.append({"role": "assistant", "content": reply or "Đã cập nhật kết quả so sánh."})
    else:
        err = f"⚠️ Không so sánh được: {res.get('error', 'vui lòng thử lại.')}"
        if is_auto:
            st.session_state.compare_summary = err
        else:
            st.session_state.compare_msgs.append({"role": "assistant", "content": err})
    st.rerun()


def page_compare() -> None:
    products = st.session_state.compare_products

    # ---- Chưa có sản phẩm: so sánh trực tiếp theo tên ----
    if not products:
        prompt = st.chat_input("Nhập 2–3 sản phẩm, ví dụ: iPhone 16 vs Galaxy S25")
        ui.empty_state(
            "⚖️",
            "So sánh đối đầu",
            "Nhập tên 2–3 sản phẩm bất kỳ, hoặc tìm ở tab Tìm sản phẩm rồi chọn mẫu để so sánh.",
        )
        with st.form("direct_compare", clear_on_submit=True, border=False):
            c1, c2 = st.columns([4, 1], vertical_alignment="bottom")
            typed = c1.text_input(
                "Sản phẩm cần so sánh",
                placeholder="Ví dụ: MacBook Air M3 và Dell XPS 13",
                label_visibility="collapsed",
            )
            submitted = c2.form_submit_button("So sánh", type="primary", use_container_width=True)
        c1, c2 = st.columns(2, gap="small")
        c1.button("← Tìm sản phẩm trước", on_click=go_to, args=(PAGE_FIND,), use_container_width=True)
        c2.button(
            "Thử: iPhone 16 vs Galaxy S25",
            on_click=lambda: st.session_state.update(pending_compare_fetch="iPhone 16 và Samsung Galaxy S25"),
            use_container_width=True,
        )

        query = (
            st.session_state.pending_compare_fetch
            or (typed.strip() if submitted and typed and typed.strip() else None)
            or (prompt.strip() if prompt and prompt.strip() else None)
        )
        st.session_state.pending_compare_fetch = None
        if query:
            with st.spinner("Đang tra cứu thông số các sản phẩm..."):
                res = run_finder_agent(
                    f"Chỉ trả về đúng các sản phẩm sau với thông số chi tiết để so sánh: {query}",
                    chat_history=[],
                    api_key=api_key,
                    model_name=model,
                )
            found = (res.get("data") or {}).get("recommended_products") or []
            if res.get("success") and len(found) >= 2:
                start_compare(found[:4], query)
                st.rerun()
            else:
                st.warning("Không tìm đủ thông tin sản phẩm. Hãy thử ghi tên cụ thể hơn (kèm hãng và đời máy).")
        return

    prompt = st.chat_input("Hỏi thêm về các mẫu đang so sánh...")

    # ---- Thanh sản phẩm đang so sánh ----
    c1, c2 = st.columns([5, 1], vertical_alignment="center")
    with c1:
        ui.compare_chips(products)
    with c2:
        st.button("Đổi mẫu", on_click=reset_compare, use_container_width=True)

    # ---- Xử lý truy vấn (tự động lần đầu / nút nhanh / chat) ----
    query = st.session_state.pending_compare or (prompt.strip() if prompt and prompt.strip() else None)
    st.session_state.pending_compare = None
    if query:
        run_compare_query(query)

    result = st.session_state.compare_result
    if result:
        winner = result.get("winner_name")
        if winner:
            ui.winner_banner(winner, result.get("winner_reason", ""))
        if st.session_state.compare_summary:
            with st.container(border=True):
                st.markdown("**Nhận xét tổng quan**")
                st.markdown(st.session_state.compare_summary)
        items = result.get("rankings") or result.get("comparison_items") or []
        if items:
            ui.section("Điểm phù hợp", "Thang 100")
            ui.score_grid(items, winner)
    elif st.session_state.compare_summary:
        st.warning(st.session_state.compare_summary)

    ui.section("Bảng thông số", f"{len(products)} sản phẩm")
    ui.spec_table(products)

    # ---- Hỏi đáp thêm ----
    ui.section("Hỏi thêm về các mẫu này")
    cols = st.columns(len(QUICK_QUESTIONS), gap="small")
    for i, (label, q) in enumerate(QUICK_QUESTIONS):
        cols[i].button(label, on_click=ask_compare, args=(q,), use_container_width=True, key=f"qq_{i}")
    for m in st.session_state.compare_msgs:
        with st.chat_message(m["role"], avatar="🧑" if m["role"] == "user" else "⚖️"):
            st.markdown(m["content"])


if st.session_state.page == PAGE_COMPARE:
    page_compare()
else:
    page_find()
