"""Shared format-preserving helpers for populating INT531 .docx templates."""

import xml.etree.ElementTree as ET
import zipfile
import docx


NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def set_cell_text(cell, text: str) -> None:
    """Populate a table cell without overriding paragraph style or docDefaults font/size."""
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for extra in p.runs[1:]:
            extra.text = ""
    else:
        p.add_run(text)


def set_paragraph_text(p, text: str) -> None:
    """Populate an empty or single-placeholder paragraph while keeping its style."""
    if p.runs:
        p.runs[0].text = text
        for extra in p.runs[1:]:
            extra.text = ""
    else:
        p.add_run(text)


def replace_ellipsis_runs(p, replacements: list[str]) -> None:
    """Replace runs containing ellipsis placeholders in order, keeping sibling bold runs intact."""
    idx = 0
    for r in p.runs:
        if "…" in r.text and idx < len(replacements):
            r.text = replacements[idx]
            idx += 1


def verify_font_preservation(template_path: str, output_path: str) -> None:
    """Assert styles.xml font/size signatures and document.xml font overrides match template."""
    def style_sig(path: str):
        with zipfile.ZipFile(path) as z:
            root = ET.fromstring(z.read("word/styles.xml"))
        sigs = []
        for s in root.findall(".//w:style", NS):
            sid = s.attrib.get(f"{{{NS['w']}}}styleId")
            rf = [e.attrib for e in s.findall(".//w:rFonts", NS)]
            sz = [e.attrib for e in s.findall(".//w:sz", NS)]
            sigs.append((sid, rf, sz))
        dd_rf = [e.attrib for e in root.findall(".//w:docDefaults//w:rFonts", NS)]
        dd_sz = [e.attrib for e in root.findall(".//w:docDefaults//w:sz", NS)]
        return (dd_rf, dd_sz, sigs)

    assert style_sig(template_path) == style_sig(output_path), "styles.xml font/size changed!"
    with zipfile.ZipFile(template_path) as zt, zipfile.ZipFile(output_path) as zo:
        troot = ET.fromstring(zt.read("word/document.xml"))
        oroot = ET.fromstring(zo.read("word/document.xml"))
        assert len(troot.findall(".//w:rPr/w:rFonts", NS)) == len(oroot.findall(".//w:rPr/w:rFonts", NS))
        assert len(troot.findall(".//w:rPr/w:sz", NS)) == len(oroot.findall(".//w:rPr/w:sz", NS))
