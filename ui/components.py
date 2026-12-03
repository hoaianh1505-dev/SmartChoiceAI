# -*- coding: utf-8 -*-
"""
Các component hiển thị của SmartChoice AI.
Lưu ý quan trọng: HTML truyền vào st.markdown phải KHÔNG có thụt đầu dòng,
nếu không Markdown sẽ hiểu là code block và in ra mã HTML thô.
"""

import html
import re
from typing import Any, Dict, List, Optional

import streamlit as st

from agents.finder import build_product_links


# ----------------- Tiện ích -----------------
def _esc(val: Any) -> str:
    return html.escape(str(val if val is not None else ""))


def render_html(markup: str) -> None:
    """Render HTML an toàn: xoá thụt đầu dòng & dòng trống để Markdown không biến thành code block."""
    compact = "".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(compact, unsafe_allow_html=True)


def safe_score(val: Any, default: int = 75) -> int:
    try:
        if isinstance(val, (int, float)):
            return max(0, min(100, int(round(val))))
        nums = re.findall(r"\d+", str(val))
        if nums:
            return max(0, min(100, int(nums[0])))
    except Exception:
        pass
    return default


def format_price(price: Any) -> str:
    if isinstance(price, (int, float)) and price > 0:
        return f"{int(price):,}".replace(",", ".") + " ₫"
    if price:
        return _esc(price)
    return "Đang cập nhật"


def _links_html(name: str, links: Optional[Dict[str, str]] = None, compact: bool = False) -> str:
    links = links or build_product_links(name)
    if not links:
        return ""
    if compact:
        return (
            '<div class="pc-links two">'
            f'<a class="primary" href="{_esc(links["shopee"])}" target="_blank" rel="noopener">Shopee ↗</a>'
            f'<a href="{_esc(links["google_shopping"])}" target="_blank" rel="noopener">So giá Google ↗</a>'
            "</div>"
        )
    return (
        '<div class="pc-links">'
        f'<a class="primary" href="{_esc(links["shopee"])}" target="_blank" rel="noopener">Shopee</a>'
        f'<a href="{_esc(links["lazada"])}" target="_blank" rel="noopener">Lazada</a>'
        f'<a href="{_esc(links["tiki"])}" target="_blank" rel="noopener">Tiki</a>'
        f'<a href="{_esc(links["google_shopping"])}" target="_blank" rel="noopener">Google</a>'
        "</div>"
    )


# ----------------- Header & khung -----------------
def header() -> None:
    render_html("""
    <div class="sc-header">
      <div class="sc-logo">🛍️</div>
      <div>
        <p class="sc-title">SmartChoice AI</p>
        <p class="sc-desc">Trợ lý mua sắm: tìm đúng sản phẩm theo ngân sách, mua nhanh và so sánh rõ ràng.</p>
      </div>
    </div>
    """)


def empty_state(icon: str, title: str, subtitle: str) -> None:
    render_html(f"""
    <div class="sc-empty">
      <div class="sc-empty-icon">{icon}</div>
      <div>
        <p class="sc-empty-title">{_esc(title)}</p>
        <p class="sc-empty-sub">{_esc(subtitle)}</p>
      </div>
    </div>
    """)


def hint(text: str) -> None:
    render_html(f'<div class="sc-hint">{_esc(text)}</div>')


def section(title: str, count_label: str = "") -> None:
    count_html = f'<span class="sc-count">{_esc(count_label)}</span>' if count_label else ""
    render_html(f"""
    <div class="sc-section">
      <p class="sc-section-title">{_esc(title)}</p>
      {count_html}
    </div>
    """)


# ----------------- Thẻ sản phẩm -----------------
def product_card(p: Dict[str, Any], is_best: bool = False) -> None:
    name = str(p.get("name", "")).strip()
    brand = str(p.get("brand", "")).strip()
    badge = '<span class="pc-badge">★ Đề xuất số 1</span>' if is_best else ""

    specs = p.get("specifications") or {}
    spec_items = ""
    if isinstance(specs, dict) and specs:
        spec_items = "".join(
            f"<li><span>{_esc(k)}</span><span>{_esc(v)}</span></li>"
            for k, v in list(specs.items())[:4]
        )
    elif p.get("highlight_specs"):
        spec_items = f"<li><span>Nổi bật</span><span>{_esc(p.get('highlight_specs'))}</span></li>"
    specs_html = f'<ul class="pc-specs">{spec_items}</ul>' if spec_items else ""

    reason = p.get("reason")
    reason_html = f'<div class="pc-reason"><b>Vì sao nên chọn:</b> {_esc(reason)}</div>' if reason else ""

    render_html(f"""
    <div class="pc{' best' if is_best else ''}">
      <div class="pc-top"><span class="pc-brand">{_esc(brand)}</span>{badge}</div>
      <p class="pc-name">{_esc(name)}</p>
      <div class="pc-price">{format_price(p.get('price_vnd'))}<small>giá tham khảo</small></div>
      {specs_html}
      {reason_html}
      {_links_html(name, p.get('product_links'))}
    </div>
    """)


def product_grid(products: List[Dict[str, Any]], best_name: Optional[str] = None) -> None:
    best_lower = str(best_name or "").lower().strip()
    for i in range(0, len(products), 2):
        cols = st.columns(2, gap="medium")
        for j in range(2):
            if i + j >= len(products):
                break
            p = products[i + j]
            pname = str(p.get("name", "")).lower()
            is_best = bool(p.get("is_best_pick")) or (bool(best_lower) and best_lower in pname)
            with cols[j]:
                product_card(p, is_best=is_best)


# ----------------- So sánh -----------------
def compare_chips(products: List[Dict[str, Any]]) -> None:
    parts = []
    for i, p in enumerate(products):
        if i > 0:
            parts.append('<span class="cmp-vs">VS</span>')
        parts.append(f'<span class="cmp-chip">{_esc(p.get("name", ""))}</span>')
    render_html(f'<div class="cmp-chips">{"".join(parts)}</div>')


def spec_table(products: List[Dict[str, Any]]) -> None:
    """Bảng đối chiếu dạng dọc: mỗi hàng là 1 tiêu chí, mỗi cột là 1 sản phẩm (dễ đọc hơn bảng ngang)."""
    keys: List[str] = []
    for p in products:
        specs = p.get("specifications") or {}
        if isinstance(specs, dict):
            for k in specs.keys():
                if k not in keys:
                    keys.append(k)

    head = "".join(f"<th>{_esc(p.get('name', ''))}</th>" for p in products)
    rows = ['<tr><th>Giá tham khảo</th>' + "".join(
        f'<td class="price">{format_price(p.get("price_vnd"))}</td>' for p in products
    ) + "</tr>"]
    rows.append('<tr><th>Thương hiệu</th>' + "".join(
        f"<td>{_esc(p.get('brand', '—'))}</td>" for p in products
    ) + "</tr>")
    for k in keys:
        cells = ""
        for p in products:
            specs = p.get("specifications") or {}
            v = specs.get(k, "—") if isinstance(specs, dict) else "—"
            cells += f"<td>{_esc(v)}</td>"
        rows.append(f"<tr><th>{_esc(k)}</th>{cells}</tr>")

    render_html(f"""
    <div class="st-wrap">
      <table class="st">
        <thead><tr><th>Tiêu chí</th>{head}</tr></thead>
        <tbody>{''.join(rows)}</tbody>
      </table>
    </div>
    """)


def winner_banner(name: str, reason: str) -> None:
    render_html(f"""
    <div class="win">
      <div class="win-icon">🏆</div>
      <div>
        <div class="win-label">Nên mua nhất</div>
        <p class="win-name">{_esc(name)}</p>
        <p class="win-reason">{_esc(reason)}</p>
      </div>
    </div>
    """)


def score_card(item: Dict[str, Any], is_top: bool = False) -> None:
    name = str(item.get("name", ""))
    score = safe_score(item.get("suitability_score") or item.get("overall_score"), 80)

    bars = ""
    crit = item.get("criteria_scores") or {}
    if isinstance(crit, dict):
        for k, v in crit.items():
            sv = safe_score(v)
            bars += (
                '<div class="bar">'
                f'<div class="bar-top"><span>{_esc(str(k).replace("_", " "))}</span><b>{sv}</b></div>'
                f'<div class="bar-track"><div class="bar-fill" style="width:{sv}%"></div></div>'
                "</div>"
            )

    pros = "".join(f"<li>{_esc(x)}</li>" for x in (item.get("pros") or []))
    cons = "".join(f"<li>{_esc(x)}</li>" for x in (item.get("cons") or []))
    pros_html = f'<div class="pl-title">Ưu điểm</div><ul class="pl pro">{pros}</ul>' if pros else ""
    cons_html = f'<div class="pl-title">Nhược điểm</div><ul class="pl con">{cons}</ul>' if cons else ""

    render_html(f"""
    <div class="sc-card{' top' if is_top else ''}">
      <div class="sc-card-head">
        <div class="sc-card-name">{_esc(name)}</div>
        <div class="sc-score">{score}<small>/100</small></div>
      </div>
      {bars}
      {pros_html}
      {cons_html}
      <div style="margin-top:auto">{_links_html(name, compact=True)}</div>
    </div>
    """)


def score_grid(items: List[Dict[str, Any]], winner_name: Optional[str] = None) -> None:
    win_lower = str(winner_name or "").lower().strip()
    n_cols = min(max(len(items), 1), 3)
    for i in range(0, len(items), n_cols):
        cols = st.columns(n_cols, gap="medium")
        for j in range(n_cols):
            if i + j >= len(items):
                break
            it = items[i + j]
            is_top = bool(win_lower) and win_lower in str(it.get("name", "")).lower()
            with cols[j]:
                score_card(it, is_top=is_top)


# ----------------- Sidebar -----------------
def sidebar_status(ok: bool, text: str) -> None:
    cls = "ok" if ok else "warn"
    render_html(f'<div class="sb-status {cls}"><span class="sb-dot"></span>{_esc(text)}</div>')


def sidebar_brand() -> None:
    render_html("""
    <div class="sb-brand">🛍️ SmartChoice AI</div>
    <div class="sb-sub">Trợ lý tư vấn & so sánh mua sắm</div>
    """)


def sidebar_label(text: str) -> None:
    render_html(f'<div class="sb-label">{_esc(text)}</div>')


def sidebar_steps() -> None:
    render_html("""
    <ol class="sb-steps">
      <li>Mô tả nhu cầu và ngân sách ở ô chat.</li>
      <li>Xem gợi ý, bấm link để mua hoặc so giá.</li>
      <li>Chọn 2–4 mẫu và bấm <b>So sánh</b> để xem điểm & mẫu nên mua.</li>
    </ol>
    """)

