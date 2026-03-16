#!/usr/bin/env python3
"""Markdown to HTML — headings, bold, italic, code, links, lists."""
import re
def md_to_html(text):
    lines=text.split("\n");html=[];in_list=False
    for line in lines:
        # Headings
        m=re.match(r'^(#{1,6})\s+(.*)',line)
        if m:
            if in_list:html.append("</ul>");in_list=False
            n=len(m[1]);html.append(f"<h{n}>{inline(m[2])}</h{n}>");continue
        # List items
        m=re.match(r'^[-*]\s+(.*)',line)
        if m:
            if not in_list:html.append("<ul>");in_list=True
            html.append(f"<li>{inline(m[1])}</li>");continue
        if in_list:html.append("</ul>");in_list=False
        # Paragraph
        if line.strip():html.append(f"<p>{inline(line)}</p>")
    if in_list:html.append("</ul>")
    return"\n".join(html)
def inline(text):
    text=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',text)
    text=re.sub(r'\*(.+?)\*',r'<em>\1</em>',text)
    text=re.sub(r'`(.+?)`',r'<code>\1</code>',text)
    text=re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2">\1</a>',text)
    return text
def main():
    md="# Hello\n\nThis is **bold** and *italic*.\n\n- item1\n- item2"
    print(md_to_html(md))
if __name__=="__main__":main()
