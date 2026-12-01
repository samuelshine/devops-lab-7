# Builds DevOps-Lab-7-Documentation.docx from the screenshots folder.
# Uses the Lab 5 document only as a style template (fonts, heading colours, A4).
import copy, os, sys
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.dirname(HERE)
doc = Document(os.path.join(LAB, '..', 'lab-5', 'DevOps-Lab-5-Documentation.docx'))
body = doc.element.body
for el in list(body):
    if not el.tag.endswith('sectPr'): body.remove(el)
for sec in doc.sections:
    for part in (sec.footer, sec.header, sec.first_page_footer):
        for el in part._element.iter(qn('w:t')):
            if el.text and 'Lab 5' in el.text: el.text = el.text.replace('Lab 5', 'Lab 7')

def p(text, style=None, bold=False, size=None, align=None, after=6):
    para = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    r = para.add_run(text); r.bold = bold
    if size: r.font.size = Pt(size)
    if align: para.alignment = align
    para.paragraph_format.space_after = Pt(after)
    return para

def table(rows, widths):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    borders = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        b = OxmlElement(f'w:{side}'); b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4'); b.set(qn('w:color'), 'BFBFBF'); borders.append(b)
    t._tbl.tblPr.append(borders)
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''; r = c.paragraphs[0].add_run(val); r.bold = (i == 0); r.font.size = Pt(10)
            c.width = Inches(widths[j])
            if i == 0:
                shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), 'DEEAF6'); c._tc.get_or_add_tcPr().append(shd)
    doc.add_paragraph()

def shot(n, caption, img):
    p(f'{n}. {caption}', after=4).paragraph_format.keep_with_next = True
    path = os.path.join(LAB, 'screenshots', img)
    w, h = Image.open(path).size
    width = 6.2
    if h / w * width > 8.3: width = 8.3 * w / h
    para = doc.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.add_run().add_picture(path, width=Inches(width))
    para.paragraph_format.space_after = Pt(14)

p('DevOps Lab 7', style='Title')
p('CI/CD pipelines with Jenkins and GitHub Actions', size=13)
table([['Field', 'Details'], ['Name', 'Samuel Shine'], ['Roll Number', '2547149'], ['Subject', 'DevOps'],
       ['Programme', 'MCA, Christ University'], ['Date', '1 December 2026'],
       ['GitHub', 'https://github.com/samuelshine/devops-lab-7']], [1.6, 4.6])

p('Aim', style='Heading1')
p('Build, test and deploy one app with Jenkins and GitHub Actions.')
p('The app', style='Heading1')
p('pipeline-demo is a small Node app with two tests and a Dockerfile.')
p('Its page shows the version, build number, commit and which tool deployed it.')
p('Environment', style='Heading1')
table([['Tool', 'Version / detail'],
       ['Jenkins', '2.580.3 LTS in Docker, Pipeline, Git and Stage View plugins'],
       ['Docker Engine', '29.9.3, Docker Desktop on macOS (Apple Silicon)'],
       ['GitHub Actions', 'ubuntu-latest runners, Node 22'],
       ['Registry', 'GitHub Container Registry (ghcr.io)'],
       ['Node.js', 'v26 on the Mac, v20 inside Jenkins']], [1.6, 4.6])
p('Pipelines', style='Heading1')
table([['Tool', 'Stages', 'Deploys to'],
       ['Jenkins', 'Checkout, Install, Test, Build Image, Deploy', 'Container on localhost:8081'],
       ['GitHub Actions', 'build job (install, test, image), deploy job (push, smoke test)', 'ghcr.io/samuelshine/pipeline-demo']],
      [1.3, 2.9, 2.0])

p('Steps', style='Heading1')
steps = [
 ('Setup', [
  'Checked Docker, Git, Node and the GitHub CLI before starting.',
  'The lab has the app, a Jenkinsfile and one workflow.',
  'Ran the two app tests locally, and both passed.',
  'The Jenkinsfile has five stages, from checkout to deploy.',
  'The workflow runs a build job, then a deploy job.',
  'Created the public devops-lab-7 repo and pushed main with gh.']),
 ('GitHub Actions', [
  'The first run failed at Test, so deploy never ran.',
  'Node 22 rejected the test folder path; fixed it and pushed.',
  'Run 2 passed both jobs, build first and deploy after.',
  'Deploy pushed the image to GHCR and passed the smoke test.']),
 ('Jenkins', [
  'The Jenkins image adds the Docker CLI, Node and pipeline plugins.',
  'Started Jenkins in Docker with the host Docker socket mounted.',
  'Build 1 failed because Debian 13 moved docker into docker-cli.',
  'After the fix, build 2 passed every stage in Stage View.',
  'The console shows passing tests, the built image and the deploy.']),
 ('Automatic trigger', [
  'Added pollSCM, then pushed release 1.1.0 without touching Jenkins.',
  'Jenkins polled GitHub and ran build 4 on its own.',
  'Both pipelines now serve version 1.1.0 from the same commit.',
  'Jenkins build 4 serves version 1.1.0 on port 8081.',
  'The GHCR image from GitHub Actions shows the same commit.']),
]
imgs = sorted(f for f in os.listdir(os.path.join(LAB, 'screenshots')) if f.endswith('.png'))
caps = [c for _, cs in steps for c in cs]
assert len(imgs) == len(caps), (len(imgs), len(caps))
assert all(len(c.split()) <= 12 for c in caps), [c for c in caps if len(c.split()) > 12]
n = 0
for head, cs in steps:
    p(head, style='Heading2')
    for c in cs:
        shot(n + 1, c, imgs[n]); n += 1

p('Problems I ran into', style='Heading1')
for t in ['Node 22 treats "node --test test/" as a file, so tests failed.',
          'The docker.io package on Debian 13 has no docker binary.',
          'The GHCR image is amd64 only, so the Mac pulls it with --platform.',
          'GitHub cannot reach localhost, so Jenkins polls instead of using a webhook.']:
    p(t)
p('Result', style='Heading1')
for t in ['Both tools stopped before deploy when a stage failed.',
          'One push to main ran both pipelines with no manual step.',
          'Jenkins runs version 1.1.0 on port 8081; GHCR holds the same release.']:
    p(t)
out = os.path.join(LAB, 'DevOps-Lab-7-Documentation.docx'); doc.save(out); print(out)
