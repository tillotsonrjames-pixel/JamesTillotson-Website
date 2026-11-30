"""Turn the resume .docx into an HTML fragment for the website, so the page and the PDF never drift apart."""
import sys, html, docx
d = docx.Document(sys.argv[1])
out, in_list = [], False
def esc(s): return html.escape(s, quote=False)
def close_list():
    global in_list
    if in_list: out.append('</ul>'); in_list = False
for i, p in enumerate(d.paragraphs):
    text = p.text.strip()
    if not text: continue
    style = p.style.name
    first = next((r for r in p.runs if r.text.strip()), None)
    if style == 'Heading 1':
        close_list(); out.append(f'<h3 class="r-name">{esc(text)}</h3>')
    elif i == 1:  # contact line
        out.append('<p class="r-contact">(719) 744-3873 <span>|</span> TillotsonRJames@gmail.com <span>|</span> '
                   '<a href="https://www.linkedin.com/in/james-tillotson" target="_blank" rel="noopener">linkedin.com/in/james-tillotson</a></p>')
    elif style == 'Heading 2':
        close_list(); out.append(f'<h4 class="r-sec">{esc(text)}</h4>')
    elif style == 'List Paragraph':
        if not in_list: out.append('<ul class="r-list">'); in_list = True
        lead = ''.join(r.text for r in p.runs if r.bold).strip()
        if lead and text.startswith(lead):
            out.append(f'<li><b>{esc(lead)}</b> {esc(text[len(lead):].strip())}</li>')
        else:
            out.append(f'<li>{esc(text)}</li>')
    elif '\t' in p.text:
        close_list()
        left, right = [s.strip() for s in p.text.split('\t', 1)]
        if style == 'Heading 3' or (first is not None and first.bold):
            out.append(f'<div class="r-row r-org"><b>{esc(left)}</b><span>{esc(right)}</span></div>')
        else:
            out.append(f'<div class="r-row r-role"><i>{esc(left)}</i><span>{esc(right)}</span></div>')
    else:
        close_list(); out.append(f'<p>{esc(text)}</p>')
close_list()
print('\n'.join(out))
