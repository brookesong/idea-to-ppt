#!/usr/bin/env python3
"""将方案 Markdown 转为 .pptx（深色科技风）
用法: python3 html2pptx.py <proposal.md> <output.pptx>
"""
import sys, re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BG = RGBColor(0x0a, 0x0a, 0x0a)
WHITE = RGBColor(0xf0, 0xf0, 0xf0)
GRAY = RGBColor(0xaa, 0xaa, 0xaa)
PURPLE = RGBColor(0x66, 0x7e, 0xea)
PINK = RGBColor(0xf5, 0x57, 0x6c)

def set_bg(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG

def add_text(slide, text, left, top, width, height, size=18, color=WHITE, bold=False, align=PP_ALIGN.CENTER):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = "Microsoft YaHei"
    p.alignment = align

def parse_md(path):
    """从 markdown 提取标题和各 ## 节"""
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    title = ""
    sections = []
    current_title = None
    current_body = []
    for line in content.split('\n'):
        if line.startswith('# ') and not title:
            title = line[2:].strip()
        elif line.startswith('## '):
            if current_title:
                sections.append((current_title, '\n'.join(current_body).strip()))
            current_title = line[3:].strip()
            current_body = []
        elif current_title:
            current_body.append(line)
    if current_title:
        sections.append((current_title, '\n'.join(current_body).strip()))
    return title, sections

def build_pptx(title, sections, output):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # 封面
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s)
    add_text(s, title, 0, 2.5, 13.333, 1.5, 44, PURPLE, True)

    # 各节
    for sec_title, body in sections:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        set_bg(s)
        add_text(s, sec_title, 0, 0.5, 13.333, 1, 36, PURPLE, True)
        # 截取要点，每页不超过8行
        lines = [l.strip().lstrip('-•* ') for l in body.split('\n') if l.strip() and not l.startswith('|') and not l.startswith('#')][:8]
        text = '\n'.join(f"→ {l}" if not l.startswith('→') else l for l in lines)
        add_text(s, text, 1.5, 2, 10, 4.5, 18, GRAY, align=PP_ALIGN.LEFT)

    # 结尾
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s)
    add_text(s, "谢谢", 0, 3, 13.333, 1.5, 48, PURPLE, True)

    prs.save(output)
    print(f"已保存: {output}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(f"用法: {sys.argv[0]} <proposal.md> <output.pptx>")
        sys.exit(1)
    title, sections = parse_md(sys.argv[1])
    build_pptx(title, sections, sys.argv[2])
