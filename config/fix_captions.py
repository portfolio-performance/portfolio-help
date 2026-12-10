import html
import re

print("[fix_captions] Hook erfolgreich geladen!")

PREFIX_BY_IDENT = {
    "Abbildung": "Abbildung {i}.",
    "Figure": "Figure {i}.",
    "图": "图 {i}：",
}

def on_post_page(output, **kwargs):
    if "figure-caption" not in output:
        return output

    # 1. Escaped Tags wiederherstellen & Leerzeichen vor class= ergänzen
    output = re.sub(
        r"&lt;figure-caption\b(.*?)&gt;",
        lambda m: f"<figure-caption{html.unescape(m.group(1))}>",
        output,
    )
    output = re.sub(
        r'(<figure-caption\b[^>]*?identifier="[^"]+")(class=)',
        r'\1 \2',
        output,
    )

    counter = [0]

    # 2. Fall A: mkdocs-caption hat schon ein <figure> mit falscher Caption gebaut (eingerückt in Listen)
    pattern_fig = re.compile(
        r'<p>\s*<figure-caption\b([^>]*)>\s*</p>\s*'
        r'<p>([^<]{1,400})</p>'
        r'([\s\S]{0,600}?)'
        r'<figure([^>]*)>\s*<figcaption([^>]*)>([^\d<]{1,25}(\d+)[.:：]?)[^<]*</figcaption>\s*(.*?)</figure>',
    )

    def _replace_fig(m):
        raw_attrs = re.sub(r'\bidentifier="[^"]*"', '', m.group(1)).strip()
        caption_text = m.group(2).strip()
        between = m.group(3)
        fig_attrs = m.group(4)
        cap_attrs = m.group(5)
        prefix = m.group(6).strip()
        counter[0] = int(m.group(7))
        inner = m.group(8).strip()

        merged = f"{fig_attrs} {raw_attrs}".strip()
        fig_attr_str = f" {merged}" if merged else ""
        return f'{between}<figure{fig_attr_str}><figcaption{cap_attrs}>{prefix} {caption_text}</figcaption>{inner}</figure>'

    output = pattern_fig.sub(_replace_fig, output)

    # 3. Fall B: Normales Bild im Fließtext (ohne <figure> von mkdocs-caption)
    pattern_img = re.compile(
        r'<p>\s*<figure-caption\b([^>]*)>\s*</p>\s*'
        r'<p>(.*?)</p>'
        r'([\s\S]{0,250}?)'
        r'(<img\b[^>]*>)',
    )

    def _replace_img(m):
        attrs_raw = m.group(1)
        ident_m = re.search(r'identifier="([^"]*)"', attrs_raw)
        ident = ident_m.group(1) if ident_m else "Figure"

        counter[0] += 1
        tmpl = PREFIX_BY_IDENT.get(ident, f"{ident} {{i}}.")
        prefix = tmpl.format(i=counter[0])

        clean_attrs = re.sub(r'\bidentifier="[^"]*"', '', attrs_raw).strip()
        caption_text = m.group(2).strip()
        img_tag = m.group(4).strip()
        fig_attr_str = f" {clean_attrs}" if clean_attrs else ""
        return f'<figure{fig_attr_str}><figcaption>{prefix} {caption_text}</figcaption>{img_tag}</figure>'

    return pattern_img.sub(_replace_img, output)
