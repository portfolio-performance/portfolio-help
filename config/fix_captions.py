import html
import re

print("[fix_captions] Hook loaded!")


def on_post_page(output, **kwargs):
    if "figure-caption" not in output:
        return output

    # 1. Falls escaped, wiederherstellen + Leerzeichen vor class= ergänzen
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

    # 2. Schnelles, lineares Regex (ohne Backtracking-Gefahr, max. 800 Zeichen Abstand)
    pattern = re.compile(
        r'<p>\s*<figure-caption\b([^>]*)>\s*</p>\s*'
        r'<p>([^<]{1,400})</p>'
        r'([\s\S]{0,600}?)'
        r'<figure([^>]*)>\s*<figcaption([^>]*)>(\w+\s+\d+\.)[^<]*</figcaption>\s*(.*?)</figure>',
    )

    def _replace(m):
        raw_attrs = re.sub(r'\bidentifier="[^"]*"', '', m.group(1)).strip()
        caption_text = m.group(2).strip()
        between = m.group(3)
        fig_attrs = m.group(4)
        cap_attrs = m.group(5)
        prefix = m.group(6).strip()
        inner = m.group(7).strip()

        merged = f"{fig_attrs} {raw_attrs}".strip()
        fig_attr_str = f" {merged}" if merged else ""
        return f'{between}<figure{fig_attr_str}><figcaption{cap_attrs}>{prefix} {caption_text}</figcaption>{inner}</figure>'

    return pattern.sub(_replace, output)
