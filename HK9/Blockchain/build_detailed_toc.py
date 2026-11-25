import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn
import re
import shutil

source_path = r'd:\CNTT2311\tailieuCNTT2311\HK9\Blockchain\main.docx.bak'
dest_path = r'd:\CNTT2311\tailieuCNTT2311\HK9\Blockchain\main_chi_tiet.docx'
dest_alt_path = r'd:\CNTT2311\tailieuCNTT2311\HK9\Blockchain\main_muc_luc_chi_tiet.docx'

doc = docx.Document(source_path)

# 1. Identify Level 1, 2, 3 headings
headings = []
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if not t:
        continue
    m1 = re.match(r'^(Chương\s+\d+[:\.]?.*)', t, re.IGNORECASE)
    m3 = re.match(r'^(\d+\.\d+\.\d+)\.?\s+(.*)', t)
    m2 = re.match(r'^(\d+\.\d+)\.?\s+(.*)', t)
    if m1:
        headings.append({'i': i, 'lvl': 1, 'text': t, 'p': p})
    elif m3:
        headings.append({'i': i, 'lvl': 3, 'text': t, 'p': p})
    elif m2:
        headings.append({'i': i, 'lvl': 2, 'text': t, 'p': p})

print(f"Total main headings (L1-L3): {len(headings)}")

# 2. Extract Level 4 subheadings under sections
entries = []

for idx in range(len(headings)):
    curr = headings[idx]
    entries.append({'lvl': curr['lvl'], 'text': curr['text'], 'p_idx': curr['i'], 'p': curr['p']})
    
    next_i = headings[idx+1]['i'] if idx + 1 < len(headings) else len(doc.paragraphs)
    sub_items = []
    
    # 1.1.2:
    if '1.1.2' in curr['text']:
        for pi in range(curr['i'] + 1, next_i):
            pt = doc.paragraphs[pi].text.strip()
            if 'Phần đầu khối' in pt:
                sub_items.append({'lvl': 4, 'text': '1. Phần đầu khối (Block Header)', 'p_idx': pi, 'p': doc.paragraphs[pi]})
            elif 'Phần thân khối' in pt:
                sub_items.append({'lvl': 4, 'text': '2. Phần thân khối (Block Body)', 'p_idx': pi, 'p': doc.paragraphs[pi]})
            elif 'Mã băm khối' in pt:
                sub_items.append({'lvl': 4, 'text': '3. Mã băm khối (Block Hash)', 'p_idx': pi, 'p': doc.paragraphs[pi]})
                
    elif any(k in curr['text'] for k in ['2.3.1', '2.3.2', '2.3.3', '2.3.4', '2.3.5', '2.3.6']):
        for pi in range(curr['i'] + 1, next_i):
            p = doc.paragraphs[pi]
            pt = p.text.strip()
            runs = [r for r in p.runs if r.text.strip()]
            if runs and all(r.bold for r in runs) and re.match(r'^\d+\.\s+', pt):
                sub_items.append({'lvl': 4, 'text': pt.rstrip(':'), 'p_idx': pi, 'p': p})
                
    elif any(k in curr['text'] for k in ['1.4.1', '1.4.2']):
        for pi in range(curr['i'] + 1, next_i):
            p = doc.paragraphs[pi]
            pt = p.text.strip()
            runs = [r for r in p.runs if r.text.strip()]
            if runs and all(r.bold for r in runs) and re.match(r'^\(\d+\)\s+', pt):
                sub_items.append({'lvl': 4, 'text': pt.rstrip(':'), 'p_idx': pi, 'p': p})
                
    elif any(k in curr['text'] for k in ['1.5.1', '1.5.2', '1.5.3', '1.5.4']):
        standard_keys = ['Khái niệm', 'Đặc trưng', 'Ưu điểm', 'Nhược điểm', 'Ví dụ minh họa', 'Ứng dụng điển hình']
        for pi in range(curr['i'] + 1, next_i):
            p = doc.paragraphs[pi]
            pt = p.text.strip().rstrip(':')
            runs = [r for r in p.runs if r.text.strip()]
            if runs and all(r.bold for r in runs) and pt in standard_keys:
                sub_items.append({'lvl': 4, 'text': pt, 'p_idx': pi, 'p': p})
                
    elif any(k in curr['text'] for k in ['2.2.1', '2.2.2', '2.2.3', '2.2.4', '2.2.5', '2.2.6']):
        keys = ['Định nghĩa', 'Chức năng của Block', 'Block đầu tiên – Genesis Block',
                'Khái niệm', 'Các thành phần quan trọng của Block Header', 'Cơ chế hoạt động của Block Header',
                'Ví dụ thực tế', 'Nội dung chính trong Block Body', 'Tổ chức dữ liệu bằng Merkle Tree',
                'Lợi ích của Block Body và Merkle Tree', 'Cơ chế liên kết', 'Ý nghĩa bảo mật',
                'Đặc tính của Hashing trong Blockchain', 'Ứng dụng Hash trong Blockchain',
                'Lợi ích', 'Ví dụ minh họa', 'Điểm nhấn (Key Points)', 'Ý nghĩa (Key Points)']
        for pi in range(curr['i'] + 1, next_i):
            p = doc.paragraphs[pi]
            pt = p.text.strip().rstrip(':')
            runs = [r for r in p.runs if r.text.strip()]
            if runs and all(r.bold for r in runs) and pt in keys:
                sub_items.append({'lvl': 4, 'text': pt, 'p_idx': pi, 'p': p})
                
    elif any(k in curr['text'] for k in ['1.2.1', '1.2.3', '1.2.4', '1.3.1', '1.3.2', '1.3.3', '1.3.4']):
        keys = ['Vai trò của trung gian', 'Hạn chế', 'Hệ quả', 'Hệ lụy',
                'Điểm cốt lõi trong ý tưởng của Satoshi', 'Ý nghĩa',
                'Đặc trưng chính', 'Ví dụ', 'Thách thức từ Blockchain 1.0 và 2.0',
                'Đặc trưng dự kiến', 'Ví dụ xu hướng']
        for pi in range(curr['i'] + 1, next_i):
            p = doc.paragraphs[pi]
            pt = p.text.strip().rstrip(':')
            runs = [r for r in p.runs if r.text.strip()]
            if runs and all(r.bold for r in runs) and pt in keys:
                sub_items.append({'lvl': 4, 'text': pt, 'p_idx': pi, 'p': p})

    entries.extend(sub_items)

print(f"Total entries in detailed TOC: {len(entries)}")

# 3. Add bookmarks and outlineLvl to body paragraphs
for idx, e in enumerate(entries, start=1):
    p = e['p']
    bm_name = f"_Toc_{idx:04d}"
    e['bm_name'] = bm_name
    e['bm_id'] = str(idx)
    
    pPr = p._p.get_or_add_pPr()
    existing_outline = pPr.find(qn('w:outlineLvl'))
    if existing_outline is None:
        outline_elem = parse_xml(f'<w:outlineLvl {nsdecls("w")} w:val="{e["lvl"] - 1}"/>')
        pPr.append(outline_elem)
        
    bm_start = parse_xml(f'<w:bookmarkStart {nsdecls("w")} w:id="{idx}" w:name="{bm_name}"/>')
    bm_end = parse_xml(f'<w:bookmarkEnd {nsdecls("w")} w:id="{idx}"/>')
    
    # Insert bm_start right after pPr
    pPr_idx = p._p.index(pPr)
    p._p.insert(pPr_idx + 1, bm_start)
    p._p.append(bm_end)

# 4. Enable updateFields in settings
settings_elm = doc.settings._element
existing_update = settings_elm.find(qn('w:updateFields'))
if existing_update is None:
    update_elem = parse_xml(f'<w:updateFields {nsdecls("w")} w:val="true"/>')
    settings_elm.append(update_elem)

# 5. Construct TOC SDT Block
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
        <w:t>MỤC LỤC CHI TIẾT</w:t>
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
        <w:instrText xml:space="preserve"> TOC \\o "1-4" \\h \\z \\u </w:instrText>
        <w:fldChar w:fldCharType="separate"/>
      </w:r>
    </w:p>
'''

for e in entries:
    lvl = e['lvl']
    text = e['text'].replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    bm = e['bm_name']
    
    if lvl == 1:
        ind = 0
        is_b = '<w:b/>'
        sz = '24'  # 12pt
        sp_before = '140'
        sp_after = '40'
        style_val = 'TOC1'
    elif lvl == 2:
        ind = 360  # 0.25 inch
        is_b = '<w:b/>'
        sz = '23'  # 11.5pt
        sp_before = '40'
        sp_after = '20'
        style_val = 'TOC2'
    elif lvl == 3:
        ind = 720  # 0.50 inch
        is_b = ''
        sz = '22'  # 11pt
        sp_before = '20'
        sp_after = '15'
        style_val = 'TOC3'
    else:  # lvl == 4
        ind = 1080 # 0.75 inch
        is_b = ''
        sz = '21'  # 10.5pt
        sp_before = '10'
        sp_after = '10'
        style_val = 'TOC4'
        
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

doc.save(dest_path)
shutil.copyfile(dest_path, dest_alt_path)

print("Saved detailed TOC to:", dest_path)
print("Copied to:", dest_alt_path)
