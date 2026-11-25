import docx
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import re
import os

source_path = r'd:\CNTT2311\tailieuCNTT2311\HK9\Blockchain\main.docx'
test_path = r'd:\CNTT2311\tailieuCNTT2311\HK9\Blockchain\test_main_toc.docx'

doc = docx.Document(source_path)

# 1. Identify all headings
headings = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if not t:
        continue
    m1 = re.match(r'^(Chương\s+\d+[:\.]?.*)', t, re.IGNORECASE)
    m3 = re.match(r'^(\d+\.\d+\.\d+)\.?\s+(.*)', t)
    m2 = re.match(r'^(\d+\.\d+)\.?\s+(.*)', t)
    
    if m1:
        headings.append({'index': i, 'level': 1, 'text': t, 'p': p})
    elif m3:
        headings.append({'index': i, 'level': 3, 'text': t, 'p': p})
    elif m2:
        headings.append({'index': i, 'level': 2, 'text': t, 'p': p})

print(f"Identified {len(headings)} headings.")

# 2. Add bookmarks and outlineLvl to body paragraphs
# Word bookmark names must start with letter or underscore, alphanumeric + underscore
for idx, h in enumerate(headings, start=1):
    p = h['p']
    bm_name = f"_Toc_{idx:04d}"
    h['bm_name'] = bm_name
    h['bm_id'] = str(idx)
    
    pPr = p._p.get_or_add_pPr()
    # Add outlineLvl if not present
    existing_outline = pPr.find(qn('w:outlineLvl'))
    if existing_outline is None:
        outline_elem = parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="{h["level"] - 1}"/>')
        pPr.append(outline_elem)
        
    # Wrap runs in bookmark
    bm_start = parse_xml(f'<w:bookmarkStart {nsdecls("w")} w:id="{idx}" w:name="{bm_name}"/>')
    bm_end = parse_xml(f'<w:bookmarkEnd {nsdecls("w")} w:id="{idx}"/>')
    
    # Insert bm_start before first child that is run/hyperlink or at beginning
    p._p.insert(0, bm_start)
    p._p.append(bm_end)

# 3. Enable updateFields in settings
settings_elm = doc.settings._element
existing_update = settings_elm.find(qn('w:updateFields'))
if existing_update is None:
    update_elem = parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>')
    settings_elm.append(update_elem)

# 4. Construct TOC SDT Block
# Page width = 11907 dxa, margins = 567 left + 567 right -> Content width = 10773 dxa
tab_pos = 10773

sdt_xml = f'''<w:sdt {nsdecls("w")}>
  <w:sdtPr>
    <w:docPartObj>
      <w:docPartGallery w:val="Table of Contents"/>
      <w:docPartUnique/>
    </w:docPartObj>
  </w:sdtPr>
  <w:sdtContent>
    <w:p>
      <w:pPr>
        <w:jc w:val="center"/>
        <w:spacing w:before="240" w:after="360"/>
        <w:rPr>
          <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
          <w:b/>
          <w:color w:val="1F497D"/>
          <w:sz w:val="32"/>
        </w:rPr>
      </w:pPr>
      <w:r>
        <w:rPr>
          <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
          <w:b/>
          <w:color w:val="1F497D"/>
          <w:sz w:val="32"/>
        </w:rPr>
        <w:t>MỤC LỤC</w:t>
      </w:r>
    </w:p>
    <w:p>
      <w:pPr>
        <w:pStyle w:val="TOC1"/>
        <w:tabs>
          <w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/>
        </w:tabs>
      </w:pPr>
      <w:r>
        <w:fldChar w:fldCharType="begin"/>
        <w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText>
        <w:fldChar w:fldCharType="separate"/>
      </w:r>
    </w:p>
'''

for h in headings:
    lvl = h['level']
    text = h['text'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    bm = h['bm_name']
    
    if lvl == 1:
        ind = 0
        is_b = '<w:b/>'
        sz = '24' # 12pt
        sp_before = '120'
        sp_after = '40'
        style_val = 'TOC1'
    elif lvl == 2:
        ind = 360 # 0.25 inch
        is_b = '<w:b/>'
        sz = '23' # 11.5pt
        sp_before = '40'
        sp_after = '20'
        style_val = 'TOC2'
    else: # lvl == 3
        ind = 720 # 0.5 inch
        is_b = ''
        sz = '22' # 11pt
        sp_before = '20'
        sp_after = '20'
        style_val = 'TOC3'
        
    entry_p = f'''    <w:p>
      <w:pPr>
        <w:pStyle w:val="{style_val}"/>
        <w:ind w:left="{ind}"/>
        <w:tabs>
          <w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/>
        </w:tabs>
        <w:spacing w:before="{sp_before}" w:after="{sp_after}" w:line="240" w:lineRule="auto"/>
        <w:rPr>
          <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
          {is_b}
          <w:sz w:val="{sz}"/>
        </w:rPr>
      </w:pPr>
      <w:hyperlink w:anchor="{bm}" w:history="1">
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
            {is_b}
            <w:sz w:val="{sz}"/>
          </w:rPr>
          <w:t>{text}</w:t>
        </w:r>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
            <w:sz w:val="{sz}"/>
          </w:rPr>
          <w:tab/>
        </w:r>
        <w:r>
          <w:rPr>
            <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
            {is_b}
            <w:sz w:val="{sz}"/>
          </w:rPr>
          <w:fldChar w:fldCharType="begin"/>
          <w:instrText xml:space="preserve"> PAGEREF {bm} \\h </w:instrText>
          <w:fldChar w:fldCharType="separate"/>
          <w:t>1</w:t>
          <w:fldChar w:fldCharType="end"/>
        </w:r>
      </w:hyperlink>
    </w:p>
'''
    sdt_xml += entry_p

sdt_xml += '''    <w:p>
      <w:r>
        <w:fldChar w:fldCharType="end"/>
      </w:r>
    </w:p>
  </w:sdtContent>
</w:sdt>'''

sdt_elem = parse_xml(sdt_xml)

# Insert sdt_elem before first body paragraph
first_p = doc.paragraphs[0]._p
body_elem = doc._body._element
body_elem.insert(body_elem.index(first_p), sdt_elem)

# Insert Page Break after TOC (before first paragraph)
pb_xml = f'''<w:p {nsdecls("w")}>
  <w:r>
    <w:br w:type="page"/>
  </w:r>
</w:p>'''
pb_elem = parse_xml(pb_xml)
body_elem.insert(body_elem.index(first_p), pb_elem)

doc.save(test_path)
print("Successfully generated test docx with TOC at:", test_path)
