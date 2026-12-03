# -*- coding: utf-8 -*-
"""
Các component hiển thị của SmartChoice AI theo chuẩn UI/UX Pro Max:
- Dùng Lucide SVG inline thay cho emoji để sắc nét trên mọi hệ điều hành.
- Nén HTML thành một dòng trước khi đưa vào st.markdown để không bị biến thành code block.
"""

import html
import re
from typing import Any, Dict, List, Optional

import streamlit as st

from agents.finder import build_product_links


# ----------------- Lucide SVG Icons (2px stroke, sắc nét) -----------------
SVG_BAG = (
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/>'
    '<path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>'
)
SVG_SPARKLES = (
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 3l1.9 5.8a2 2 0 0 0 1.3 1.3L21 12l-5.8 1.9a2 2 0 0 0-1.3 1.3L12 21l-1.9-5.8a2 2 0 0 0-1.3-1.3L3 12l5.8-1.9a2 2 0 0 0 1.3-1.3Z"/></svg>'
)
SVG_CHECK = (
    '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M20 6 9 17l-5-5"/></svg>'
)
SVG_STAR = (
    '<svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor" stroke="none">'
    '<polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>'
)
SVG_TROPHY = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/>'
    '<path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>'
    '<path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>'
    '<path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>'
)
SVG_EXT = (
    '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg>'
)


# ----------------- Tiện ích -----------------
def _esc(val: Any) -> str:
    return html.escape(str(val if val is not None else ""))


def render_html(markup: str) -> None:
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
            f'<a class="primary" href="{_esc(links["shopee"])}" target="_blank" rel="noopener">Shopee {SVG_EXT}</a>'
            f'<a href="{_esc(links["google_shopping"])}" target="_blank" rel="noopener">Google {SVG_EXT}</a>'
            "</div>"
        )
    return (
        '<div class="pc-links">'
        f'<a class="primary" href="{_esc(links["shopee"])}" target="_blank" rel="noopener">Shopee {SVG_EXT}</a>'
        f'<a href="{_esc(links["lazada"])}" target="_blank" rel="noopener">Lazada</a>'
        f'<a href="{_esc(links["tiki"])}" target="_blank" rel="noopener">Tiki</a>'
        f'<a href="{_esc(links["google_shopping"])}" target="_blank" rel="noopener">Google</a>'
        "</div>"
    )


# ----------------- Hero & Trust Strip -----------------
def hero(kicker: str, title: str, subtitle: str, accent_phrase: str = "") -> None:
    title_html = _esc(title)
    if accent_phrase:
        esc_acc = _esc(accent_phrase)
        title_html = title_html.replace(esc_acc, f'<span class="accent-word">{esc_acc}</span>', 1)
    render_html(f"""
    <div class="hero-wrap">
      <div class="hero-kicker">{SVG_SPARKLES}<span>{_esc(kicker)}</span></div>
      <h1 class="hero-title">{title_html}</h1>
      <p class="hero-sub">{_esc(subtitle)}</p>
    </div>
    """)


def trust_strip(items: List[str]) -> None:
    html_items = "".join(
        f'<span class="trust-item">{SVG_CHECK}<span>{_esc(it)}</span></span>'
        for it in items
    )
    render_html(f'<div class="trust-strip">{html_items}</div>')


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
    badge = f'<span class="pc-badge">{SVG_STAR}<span>Đề xuất số 1</span></span>' if is_best else ""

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
      <div class="win-icon">{SVG_TROPHY}</div>
      <div>
        <div class="win-label">Lựa chọn đáng mua nhất</div>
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
    render_html(f"""
    <div class="sb-brand"><span class="sb-logo">{SVG_BAG}</span><span>SmartChoice AI</span></div>
    <div class="sb-sub">Trợ lý tư vấn & so sánh mua sắm</div>
    """)


def sidebar_steps() -> None:
    render_html("""
    <ol class="sb-steps">
      <li>Nhập nhu cầu và ngân sách của bạn.</li>
      <li>Xem gợi ý kèm link mua Shopee, Lazada, Tiki.</li>
      <li>Chọn 2–4 mẫu để AI chấm điểm và chỉ ra mẫu nên mua.</li>
    </ol>
    """)
