from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, white, black
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import Flowable
from reportlab.lib import colors

W, H = A4
MARGIN = 18*mm

# ── Palette ───────────────────────────────────────────────────────────
BLUE       = HexColor('#185FA5')
BLUE_LIGHT = HexColor('#E6F1FB')
BLUE_DARK  = HexColor('#0C447C')
TEAL       = HexColor('#0F6E56')
TEAL_LIGHT = HexColor('#E1F5EE')
TEAL_DARK  = HexColor('#085041')
GREEN      = HexColor('#3B6D11')
GREEN_LIGHT= HexColor('#EAF3DE')
AMBER      = HexColor('#854F0B')
AMBER_LIGHT= HexColor('#FAEEDA')
RED        = HexColor('#A32D2D')
RED_LIGHT  = HexColor('#FCEBEB')
PURPLE     = HexColor('#534AB7')
PURPLE_LIGHT=HexColor('#EEEDFE')
GRAY       = HexColor('#5F5E5A')
GRAY_LIGHT = HexColor('#F1EFE8')
GRAY_MID   = HexColor('#D3D1C7')
BG         = HexColor('#F7F6F2')
TEXT       = HexColor('#1A1A18')
TEXT2      = HexColor('#5F5E5A')
TEXT3      = HexColor('#888780')
BORDER     = HexColor('#C8C6BC')

# ── Styles ────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()

def S(name, **kw):
    base = kw.pop('parent', 'Normal')
    s = ParagraphStyle(name, parent=styles[base], **kw)
    return s

Title      = S('DocTitle', fontSize=26, fontName='Helvetica-Bold', textColor=TEXT, leading=32, spaceAfter=4)
Subtitle   = S('DocSub',   fontSize=13, fontName='Helvetica',      textColor=TEXT2, spaceAfter=16)
H1         = S('H1',       fontSize=17, fontName='Helvetica-Bold', textColor=TEXT, leading=22, spaceBefore=18, spaceAfter=8)
H2         = S('H2',       fontSize=13, fontName='Helvetica-Bold', textColor=TEXT, leading=17, spaceBefore=12, spaceAfter=6)
Body       = S('Body',     fontSize=10, fontName='Helvetica',      textColor=TEXT2, leading=15, spaceAfter=4)
Code       = S('Code',     fontSize=9,  fontName='Courier',        textColor=TEXT, leading=13, spaceAfter=4,
               backColor=BG, borderPadding=(4,6,4,6))
CodeLine   = S('CL',       fontSize=8.5,fontName='Courier',        textColor=TEXT, leading=12)
Caption    = S('Caption',  fontSize=9,  fontName='Helvetica',      textColor=TEXT3, leading=12, spaceAfter=6)
Note       = S('Note',     fontSize=9,  fontName='Helvetica-Oblique', textColor=BLUE_DARK, leading=13, spaceAfter=6,
               backColor=BLUE_LIGHT, borderPadding=(4,6,4,6))
Warn       = S('Warn',     fontSize=9,  fontName='Helvetica-Oblique', textColor=AMBER, leading=13, spaceAfter=6,
               backColor=AMBER_LIGHT, borderPadding=(4,6,4,6))
Tag        = S('Tag',      fontSize=8,  fontName='Helvetica-Bold',  textColor=BLUE_DARK)
CmdLabel   = S('CmdLbl',  fontSize=9,  fontName='Helvetica-Bold',  textColor=TEXT2, leading=13)
CmdVal     = S('CmdVal',  fontSize=9,  fontName='Courier',         textColor=TEXT, leading=13)
Small      = S('Small',   fontSize=8,  fontName='Helvetica',       textColor=TEXT3, leading=11)
TH         = S('TH',      fontSize=9,  fontName='Helvetica-Bold',  textColor=TEXT2, leading=12)
TD         = S('TD',      fontSize=9,  fontName='Helvetica',       textColor=TEXT, leading=12)
TDCode     = S('TDCode',  fontSize=8.5,fontName='Courier',         textColor=TEXT, leading=11)

# ── Custom Flowables ──────────────────────────────────────────────────
class SectionBanner(Flowable):
    def __init__(self, text, color=BLUE, bg=BLUE_LIGHT):
        Flowable.__init__(self)
        self.text = text; self.color = color; self.bg = bg
        self.width = W - 2*MARGIN; self.height = 30

    def draw(self):
        c = self.canv
        c.setFillColor(self.bg)
        c.roundRect(0, 0, self.width, self.height, 6, fill=1, stroke=0)
        c.setFillColor(self.color)
        c.roundRect(0, 0, 4, self.height, 2, fill=1, stroke=0)
        c.setFont('Helvetica-Bold', 13)
        c.setFillColor(self.color)
        c.drawString(14, 10, self.text)

class HRule(Flowable):
    def __init__(self, color=BORDER, thickness=0.5):
        Flowable.__init__(self)
        self.color = color; self.thickness = thickness
        self.width = W - 2*MARGIN; self.height = self.thickness + 6
    def draw(self):
        c = self.canv
        c.setStrokeColor(self.color)
        c.setLineWidth(self.thickness)
        c.line(0, 3, self.width, 3)

class CodeBlock(Flowable):
    def __init__(self, lines, width=None):
        Flowable.__init__(self)
        self.lines = lines
        self.width = width or (W - 2*MARGIN)
        self.height = len(lines)*12 + 16

    def draw(self):
        c = self.canv
        c.setFillColor(BG)
        c.roundRect(0, 0, self.width, self.height, 4, fill=1, stroke=0)
        c.setStrokeColor(BORDER); c.setLineWidth(0.5)
        c.roundRect(0, 0, self.width, self.height, 4, fill=0, stroke=1)
        c.setFont('Courier', 8.5)
        c.setFillColor(TEXT)
        y = self.height - 12
        for line in self.lines:
            if line.startswith('#'):
                c.setFillColor(TEXT3)
            elif line.strip().startswith(('FROM','WORKDIR','COPY','RUN','CMD','ENTRYPOINT','ENV','ARG','EXPOSE','USER','HEALTHCHECK')):
                c.setFillColor(BLUE_DARK)
            else:
                c.setFillColor(TEXT)
            c.drawString(8, y, line)
            y -= 12

class CmdTable(Flowable):
    """Renders a list of (label, command) pairs as a compact table."""
    def __init__(self, rows, width=None):
        Flowable.__init__(self)
        self.rows = rows
        self.width = width or (W - 2*MARGIN)
        self.row_h = 16
        self.height = len(rows)*self.row_h + 8

    def draw(self):
        c = self.canv
        c.setFillColor(BG)
        c.roundRect(0, 0, self.width, self.height, 4, fill=1, stroke=0)
        c.setStrokeColor(BORDER); c.setLineWidth(0.3)
        y = self.height - self.row_h
        lw = self.width * 0.38
        for i, (label, cmd) in enumerate(self.rows):
            if i % 2 == 0:
                c.setFillColor(HexColor('#EFEDE6'))
                c.rect(0, y-4, self.width, self.row_h, fill=1, stroke=0)
            c.setFont('Helvetica', 8.5)
            c.setFillColor(TEXT2)
            c.drawString(8, y+3, label)
            c.setFont('Courier', 8.5)
            c.setFillColor(TEXT)
            c.drawString(lw + 8, y+3, cmd)
            c.setStrokeColor(BORDER); c.setLineWidth(0.3)
            c.line(0, y-4, self.width, y-4)
            y -= self.row_h

class FlowDiagram(Flowable):
    """Horizontal flow boxes connected by arrows."""
    def __init__(self, boxes, width=None):
        Flowable.__init__(self)
        self.boxes = boxes  # list of (label, sublabel, color, bg)
        self.width = width or (W - 2*MARGIN)
        self.height = 60

    def draw(self):
        c = self.canv
        n = len(self.boxes)
        aw = 20  # arrow width
        bw = (self.width - aw*(n-1)) / n
        x = 0
        for i, (label, sub, col, bg) in enumerate(self.boxes):
            c.setFillColor(bg)
            c.roundRect(x, 8, bw, 44, 5, fill=1, stroke=0)
            c.setStrokeColor(col); c.setLineWidth(0.5)
            c.roundRect(x, 8, bw, 44, 5, fill=0, stroke=1)
            c.setFont('Helvetica-Bold', 9)
            c.setFillColor(col)
            c.drawCentredString(x+bw/2, 36, label)
            c.setFont('Helvetica', 7.5)
            c.setFillColor(colors.Color(col.red, col.green, col.blue, 0.75))
            c.drawCentredString(x+bw/2, 22, sub)
            x += bw
            if i < n-1:
                c.setStrokeColor(GRAY_MID); c.setLineWidth(1)
                mx = x + aw/2
                c.line(x+2, 30, x+aw-4, 30)
                c.setFillColor(GRAY_MID)
                c.polygon([x+aw-6, 26, x+aw-6, 34, x+aw-1, 30], fill=1, stroke=0)
                x += aw

class StateMachine(Flowable):
    def __init__(self, states, width=None):
        Flowable.__init__(self)
        self.states = states  # list of (label, col, bg)
        self.width = width or (W - 2*MARGIN)
        self.height = 50

    def draw(self):
        c = self.canv
        n = len(self.states)
        aw = 22
        bw = (self.width - aw*(n-1)) / n
        x = 0
        for i, (label, col, bg) in enumerate(self.states):
            c.setFillColor(bg)
            c.roundRect(x, 8, bw, 34, 5, fill=1, stroke=0)
            c.setStrokeColor(col); c.setLineWidth(0.5)
            c.roundRect(x, 8, bw, 34, 5, fill=0, stroke=1)
            c.setFont('Helvetica-Bold', 9)
            c.setFillColor(col)
            c.drawCentredString(x+bw/2, 22, label)
            x += bw
            if i < n-1:
                c.setStrokeColor(GRAY_MID); c.setLineWidth(1)
                c.line(x+2, 25, x+aw-5, 25)
                c.setFillColor(GRAY_MID)
                c.polygon([x+aw-7,21,x+aw-7,29,x+aw-1,25], fill=1, stroke=0)
                x += aw

class LayerStack(Flowable):
    def __init__(self, layers, width=None):
        Flowable.__init__(self)
        self.layers = layers  # list of (label, col, bg)
        self.width = width or 260
        self.height = len(layers)*26 + 10

    def draw(self):
        c = self.canv
        y = self.height - 26
        for label, col, bg in self.layers:
            c.setFillColor(bg)
            c.roundRect(0, y, self.width, 22, 4, fill=1, stroke=0)
            c.setStrokeColor(col); c.setLineWidth(0.5)
            c.roundRect(0, y, self.width, 22, 4, fill=0, stroke=1)
            c.setFont('Helvetica-Bold', 9)
            c.setFillColor(col)
            c.drawString(10, y+7, label)
            y -= 26

# ── Page template ──────────────────────────────────────────────────────
def add_header_footer(canvas, doc):
    canvas.saveState()
    # header line
    canvas.setStrokeColor(BORDER); canvas.setLineWidth(0.5)
    canvas.line(MARGIN, H-12*mm, W-MARGIN, H-12*mm)
    canvas.setFont('Helvetica-Bold', 8); canvas.setFillColor(BLUE)
    canvas.drawString(MARGIN, H-10*mm, '🐳 Docker Visual Guide')
    canvas.setFont('Helvetica', 8); canvas.setFillColor(TEXT3)
    canvas.drawRightString(W-MARGIN, H-10*mm, 'Complete Reference — All Sections & Commands')
    # footer
    canvas.line(MARGIN, 10*mm, W-MARGIN, 10*mm)
    canvas.setFont('Helvetica', 8); canvas.setFillColor(TEXT3)
    canvas.drawCentredString(W/2, 7*mm, f'Page {doc.page}')
    canvas.restoreState()

# ── Build story ────────────────────────────────────────────────────────
story = []
SP = lambda n=6: Spacer(1, n)

def section(title, color=BLUE, bg=BLUE_LIGHT):
    story.append(SP(10))
    story.append(SectionBanner(title, color, bg))
    story.append(SP(8))

def h2(txt):
    story.append(Paragraph(txt, H2))

def body(txt):
    story.append(Paragraph(txt, Body))

def note(txt):
    story.append(Paragraph(f'<b>Note:</b> {txt}', Note))
    story.append(SP(4))

def warn(txt):
    story.append(Paragraph(f'<b>Tip:</b> {txt}', Warn))
    story.append(SP(4))

def code(*lines):
    story.append(CodeBlock(list(lines)))
    story.append(SP(6))

def cmd_table(rows):
    story.append(CmdTable(rows))
    story.append(SP(6))

def rule():
    story.append(HRule())
    story.append(SP(4))

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# COVER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
story.append(SP(40))
story.append(Paragraph('🐳 Docker Visual Guide', Title))
story.append(Paragraph('Complete Reference — All Sections, Commands & Diagrams', Subtitle))
story.append(HRule(BLUE, 1.5))
story.append(SP(10))

# tag pills as a table
tags = [('Images','Containers','Volumes','Networking','Registry','Lifecycle')]
tag_data = [[Paragraph(t, S('tp', fontSize=8, fontName='Helvetica-Bold', textColor=BLUE_DARK)) for t in tags[0]]]
tag_table = Table(tag_data, colWidths=[(W-2*MARGIN)/6]*6)
tag_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), BLUE_LIGHT),
    ('ROUNDEDCORNERS', [6]),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
]))
story.append(tag_table)
story.append(SP(16))
story.append(Paragraph(
    'This guide covers every Docker command with explanations of what happens under the hood. '
    'Designed to match your visual note-taking style — each command paired with a diagram.', Body))
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 1. FUNDAMENTALS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('1 — Fundamentals', BLUE, BLUE_LIGHT)

h2('What is Docker?')
body('A platform to build, ship, and run containerised applications. Packages code + all dependencies into a portable unit that runs identically everywhere.')

story.append(FlowDiagram([
    ('Your code','+ dependencies', GRAY, GRAY_LIGHT),
    ('Docker Image','portable snapshot', BLUE, BLUE_LIGHT),
    ('Container','running instance', TEAL, TEAL_LIGHT),
    ('Registry','DockerHub / ECR', GREEN, GREEN_LIGHT),
], W-2*MARGIN))
story.append(SP(6))

h2('Image vs Container vs Registry')
data = [
    [Paragraph('Concept', TH), Paragraph('What it is', TH), Paragraph('Analogy', TH)],
    [Paragraph('Image', TD), Paragraph('Read-only, layered snapshot containing code + deps', TD), Paragraph('Recipe / blueprint', TD)],
    [Paragraph('Container', TD), Paragraph('Running instance of an image — isolated process with writable layer', TD), Paragraph('Cooked dish from recipe', TD)],
    [Paragraph('Registry', TD), Paragraph('Remote storage for images (DockerHub, AWS ECR, GCR)', TD), Paragraph('App store for images', TD)],
]
t = Table(data, colWidths=[42*mm, 90*mm, 52*mm])
t.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), GRAY_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('ROUNDEDCORNERS', [4]),
]))
story.append(t)
story.append(SP(8))

h2('Container vs Virtual Machine')
data2 = [
    [Paragraph('Feature', TH), Paragraph('Container', TH), Paragraph('Virtual Machine', TH)],
    [Paragraph('Boot time', TD), Paragraph('Milliseconds', TD), Paragraph('Minutes', TD)],
    [Paragraph('Size', TD), Paragraph('MBs', TD), Paragraph('GBs', TD)],
    [Paragraph('OS', TD), Paragraph('Shares host kernel', TD), Paragraph('Full OS per VM', TD)],
    [Paragraph('Isolation', TD), Paragraph('Process-level', TD), Paragraph('Hardware-level', TD)],
    [Paragraph('Overhead', TD), Paragraph('Very low', TD), Paragraph('High', TD)],
]
t2 = Table(data2, colWidths=[50*mm,65*mm,65*mm])
t2.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), GRAY_LIGHT),
    ('BACKGROUND', (1,1), (1,-1), GREEN_LIGHT),
    ('BACKGROUND', (2,1), (2,-1), AMBER_LIGHT),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(t2)
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 2. ARCHITECTURE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('2 — Architecture', TEAL, TEAL_LIGHT)

h2('Docker Engine — 3 components')
data3 = [
    [Paragraph('Component', TH), Paragraph('Role', TH)],
    [Paragraph('Docker CLI (docker)', TD), Paragraph('User-facing command line tool. Sends commands to daemon via REST API.', TD)],
    [Paragraph('Docker Daemon (dockerd)', TD), Paragraph('Background service. Manages images, containers, networks, volumes. Processes API requests.', TD)],
    [Paragraph('REST API', TD), Paragraph('Bridge between CLI and daemon. Enables programmatic control of Docker.', TD)],
]
t3 = Table(data3, colWidths=[58*mm,122*mm])
t3.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), TEAL_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(t3)
story.append(SP(10))

h2('Image Layer Caching')
body('Each Dockerfile instruction creates a cached, immutable layer. Docker reuses unchanged layers — dramatically speeding up rebuilds.')
story.append(SP(4))

stack = LayerStack([
    ('CMD ["python","app.py"]        ← Layer 4 (config)', GREEN, GREEN_LIGHT),
    ('COPY . /app                    ← Layer 3 (app code)', TEAL, TEAL_LIGHT),
    ('RUN pip install -r reqs.txt    ← Layer 2 (dependencies)', BLUE, BLUE_LIGHT),
    ('FROM python:3.11-slim          ← Layer 1 (base image)', GRAY, GRAY_LIGHT),
], W-2*MARGIN)
story.append(stack)
story.append(SP(4))
note('Put slow, rarely-changing instructions (pip install, apt-get) EARLY in the Dockerfile. Put frequently-changing COPY of source code LATE. This maximises cache hits.')

story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 3. DOCKERFILE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('3 — Dockerfile', AMBER, AMBER_LIGHT)

h2('All Instructions Reference')
instr_data = [
    [Paragraph('Instruction', TH), Paragraph('Purpose', TH), Paragraph('Example', TH)],
    [Paragraph('FROM', TDCode), Paragraph('Base image (must be first)', TD), Paragraph('FROM python:3.11-slim', TDCode)],
    [Paragraph('WORKDIR', TDCode), Paragraph('Set working directory', TD), Paragraph('WORKDIR /app', TDCode)],
    [Paragraph('COPY', TDCode), Paragraph('Copy files from host to image', TD), Paragraph('COPY . /app', TDCode)],
    [Paragraph('ADD', TDCode), Paragraph('Like COPY + extracts tarballs / supports URLs', TD), Paragraph('ADD app.tar.gz /app', TDCode)],
    [Paragraph('RUN', TDCode), Paragraph('Execute command during build (creates a layer)', TD), Paragraph('RUN pip install -r reqs.txt', TDCode)],
    [Paragraph('CMD', TDCode), Paragraph('Default command on start — overrideable', TD), Paragraph('CMD ["python","app.py"]', TDCode)],
    [Paragraph('ENTRYPOINT', TDCode), Paragraph('Always runs, hard to override', TD), Paragraph('ENTRYPOINT ["gunicorn"]', TDCode)],
    [Paragraph('ENV', TDCode), Paragraph('Set environment variable', TD), Paragraph('ENV NODE_ENV=production', TDCode)],
    [Paragraph('ARG', TDCode), Paragraph('Build-time variable (not at runtime)', TD), Paragraph('ARG VERSION=1.0', TDCode)],
    [Paragraph('EXPOSE', TDCode), Paragraph('Document port app listens on', TD), Paragraph('EXPOSE 8080', TDCode)],
    [Paragraph('VOLUME', TDCode), Paragraph('Create a mount point for persistent data', TD), Paragraph('VOLUME ["/data"]', TDCode)],
    [Paragraph('USER', TDCode), Paragraph('Set user — never run as root in prod', TD), Paragraph('USER nobody', TDCode)],
    [Paragraph('HEALTHCHECK', TDCode), Paragraph('Command to check container health', TD), Paragraph('HEALTHCHECK CMD curl -f http://localhost/', TDCode)],
    [Paragraph('LABEL', TDCode), Paragraph('Add metadata to image', TD), Paragraph('LABEL version="1.0"', TDCode)],
]
ti = Table(instr_data, colWidths=[28*mm, 78*mm, 74*mm])
ti.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), AMBER_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(ti)
story.append(SP(8))

h2('Production-ready Dockerfile (multi-stage)')
code(
    '# ── Stage 1: build ─────────────────────────────────────',
    'FROM python:3.11-slim AS builder',
    'WORKDIR /app',
    'COPY requirements.txt .',
    'RUN pip install --no-cache-dir --user -r requirements.txt',
    '',
    '# ── Stage 2: final (tiny) image ────────────────────────',
    'FROM python:3.11-slim',
    'WORKDIR /app',
    'COPY --from=builder /root/.local /root/.local',
    'COPY . .',
    'ENV PATH=/root/.local/bin:$PATH \\',
    '    PYTHONDONTWRITEBYTECODE=1 \\',
    '    PYTHONUNBUFFERED=1',
    'EXPOSE 8000',
    'USER nobody                      # never run as root',
    'HEALTHCHECK --interval=30s --timeout=5s \\',
    '  CMD curl -f http://localhost:8000/health || exit 1',
    'CMD ["gunicorn","--bind","0.0.0.0:8000","app:app"]',
)
note('Multi-stage builds: build tools stay in Stage 1. Final image only contains the runtime — dramatically smaller.')
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 4. IMAGE COMMANDS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('4 — Image Commands', PURPLE, PURPLE_LIGHT)

cmd_table([
    ('List all local images',          'docker images'),
    ('Pull an image from DockerHub',   'docker pull nginx:latest'),
    ('Build image from Dockerfile',    'docker build -t myapp:v1 .'),
    ('Build without cache',            'docker build --no-cache -t myapp:v1 .'),
    ('Delete an image',                'docker rmi myapp:v1'),
    ('Remove dangling images',         'docker image prune'),
    ('Remove all unused images',       'docker image prune -a'),
    ('Inspect image layers',           'docker history myapp:v1'),
    ('Full image metadata (JSON)',      'docker inspect myapp:v1'),
    ('Save image to tar file',         'docker save myapp:v1 > img.tar'),
    ('Load image from tar file',       'docker load < img.tar'),
    ('Tag image for registry',         'docker tag myapp:v1 user/myapp:v1'),
])
note('docker images shows: REPOSITORY  TAG  IMAGE ID  CREATED  SIZE. The <none> images are dangling layers from interrupted builds — prune them.')

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 5. CONTAINER COMMANDS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('5 — Container Commands', GREEN, GREEN_LIGHT)

h2('Lifecycle')
story.append(StateMachine([
    ('created', GRAY, GRAY_LIGHT),
    ('running', GREEN, GREEN_LIGHT),
    ('paused', PURPLE, PURPLE_LIGHT),
    ('stopped', AMBER, AMBER_LIGHT),
    ('removed', RED, RED_LIGHT),
], W-2*MARGIN))
story.append(SP(8))

cmd_table([
    ('Create & run container',          'docker run <image>'),
    ('Run detached (background)',        'docker run -d <image>'),
    ('Run interactive with shell',       'docker run -it <image> /bin/bash'),
    ('Run with custom name',             'docker run --name myapp <image>'),
    ('List running containers',          'docker ps'),
    ('List ALL containers (incl stopped)','docker ps -a'),
    ('Start a stopped container',        'docker start <name>'),
    ('Stop a running container',         'docker stop <name>'),
    ('Restart a container',              'docker restart <name>'),
    ('Pause a container',                'docker pause <name>'),
    ('Unpause a container',              'docker unpause <name>'),
    ('Delete a container',               'docker rm <name>'),
    ('Force delete running container',   'docker rm -f <name>'),
])
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 6. docker run FLAGS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('6 — docker run Flags', RED, RED_LIGHT)

h2('All essential flags')
flags_data = [
    [Paragraph('Flag', TH), Paragraph('Purpose', TH), Paragraph('Example', TH)],
    [Paragraph('-d', TDCode), Paragraph('Detached mode — run in background', TD), Paragraph('docker run -d nginx', TDCode)],
    [Paragraph('-it', TDCode), Paragraph('Interactive + TTY (for shells)', TD), Paragraph('docker run -it ubuntu bash', TDCode)],
    [Paragraph('-p host:cont', TDCode), Paragraph('Map host port to container port', TD), Paragraph('docker run -p 8080:80 nginx', TDCode)],
    [Paragraph('-v vol:/path', TDCode), Paragraph('Mount named volume at path', TD), Paragraph('docker run -v data:/app/data img', TDCode)],
    [Paragraph('-v $(pwd):/app', TDCode), Paragraph('Bind mount current directory', TD), Paragraph('docker run -v $(pwd):/app img', TDCode)],
    [Paragraph('-e KEY=val', TDCode), Paragraph('Set environment variable', TD), Paragraph('docker run -e DB_URL=... img', TDCode)],
    [Paragraph('--env-file .env', TDCode), Paragraph('Load env vars from file', TD), Paragraph('docker run --env-file .env img', TDCode)],
    [Paragraph('--name myapp', TDCode), Paragraph('Give container a name', TD), Paragraph('docker run --name web nginx', TDCode)],
    [Paragraph('--rm', TDCode), Paragraph('Auto-delete container on exit', TD), Paragraph('docker run --rm img', TDCode)],
    [Paragraph('--network mynet', TDCode), Paragraph('Attach to custom network', TD), Paragraph('docker run --network mynet img', TDCode)],
    [Paragraph('--restart policy', TDCode), Paragraph('no / always / unless-stopped / on-failure', TD), Paragraph('docker run --restart unless-stopped img', TDCode)],
    [Paragraph('--cpus 1.5', TDCode), Paragraph('Limit CPU usage', TD), Paragraph('docker run --cpus="1.5" img', TDCode)],
    [Paragraph('--memory 512m', TDCode), Paragraph('Limit memory usage', TD), Paragraph('docker run --memory="512m" img', TDCode)],
]
tf = Table(flags_data, colWidths=[40*mm, 82*mm, 58*mm])
tf.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), RED_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(tf)
story.append(SP(8))

h2('Full example combining flags')
code('docker run \\',
     '  -d \\                          # detached',
     '  --name myapp \\                # human name',
     '  --rm \\                        # auto-delete on stop',
     '  -e DB=postgres \\              # env var',
     '  -v pgdata:/data \\             # named volume',
     '  -p 8080:80 \\                  # port mapping',
     '  --network mynet \\             # custom network',
     '  --restart unless-stopped \\    # restart policy',
     '  --cpus="1.5" --memory="512m" \\# resource limits',
     '  nginx:latest')
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 7. DEBUG COMMANDS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('7 — Debug & Inspection Commands', HexColor('#993C1D'), HexColor('#FAECE7'))

cmd_table([
    ('Stream live logs',             'docker logs -f <container>'),
    ('Last 50 lines of logs',        'docker logs --tail 50 <container>'),
    ('Logs from last 5 minutes',     'docker logs --since 5m <container>'),
    ('Shell into running container', 'docker exec -it <container> /bin/bash'),
    ('Run single command inside',    'docker exec <container> cat /etc/hosts'),
    ('Full JSON metadata',           'docker inspect <container>'),
    ('Live CPU/RAM/Network stats',   'docker stats'),
    ('Stats for one container',      'docker stats <container>'),
    ('Processes inside container',   'docker top <container>'),
    ('Filesystem changes from image','docker diff <container>'),
    ('Copy file out of container',   'docker cp <container>:/var/log/app.log ./'),
    ('Copy file into container',     'docker cp ./file.txt <container>:/app/'),
    ('Port mappings',                'docker port <container>'),
])
note('docker exec spawns a NEW process inside the container namespace. The main PID 1 process is unaffected — ideal for debugging live containers.')
warn('Container exited immediately? Run: docker logs <container> — the crash reason is almost always in stderr.')

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 8. VOLUMES
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('8 — Volumes & Storage', BLUE, BLUE_LIGHT)

h2('Three storage types')
vol_data = [
    [Paragraph('Type', TH), Paragraph('Where data lives', TH), Paragraph('Command', TH), Paragraph('Use case', TH)],
    [Paragraph('Named volume', TD), Paragraph('Docker-managed disk area', TD), Paragraph('-v mydata:/app/data', TDCode), Paragraph('Databases, persistent app data', TD)],
    [Paragraph('Bind mount', TD), Paragraph('Specific host filesystem path', TD), Paragraph('-v $(pwd):/app', TDCode), Paragraph('Dev with live code reload', TD)],
    [Paragraph('tmpfs', TD), Paragraph('RAM only — gone on stop', TD), Paragraph('--tmpfs /cache', TDCode), Paragraph('Temp files, secrets in memory', TD)],
]
tv = Table(vol_data, colWidths=[34*mm, 50*mm, 52*mm, 44*mm])
tv.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), BLUE_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(tv)
story.append(SP(8))

h2('Volume management commands')
cmd_table([
    ('Create named volume',              'docker volume create mydata'),
    ('List all volumes',                 'docker volume ls'),
    ('Inspect volume (see mountpoint)',   'docker volume inspect mydata'),
    ('Delete named volume',              'docker volume rm mydata'),
    ('Remove unused anonymous volumes',  'docker volume prune'),
    ('Mount with --mount (verbose)',      'docker run --mount type=volume,src=mydata,dst=/data img'),
    ('Bind mount with --mount',          'docker run --mount type=bind,src=$(pwd),dst=/app img'),
    ('Read-only bind mount',             'docker run -v $(pwd)/cfg:/etc/cfg:ro img'),
])
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 9. NETWORKING
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('9 — Networking', TEAL, TEAL_LIGHT)

h2('Network drivers')
net_data = [
    [Paragraph('Driver', TH), Paragraph('Description', TH), Paragraph('Use case', TH)],
    [Paragraph('bridge', TDCode), Paragraph('Default. Virtual network. Custom bridges support container DNS.', TD), Paragraph('Multi-container single host', TD)],
    [Paragraph('host', TDCode), Paragraph('Container shares host network namespace — no isolation', TD), Paragraph('High-perf, no port mapping', TD)],
    [Paragraph('none', TDCode), Paragraph('No networking — fully isolated', TD), Paragraph('Batch jobs, security-sensitive', TD)],
    [Paragraph('overlay', TDCode), Paragraph('Spans multiple hosts (Docker Swarm)', TD), Paragraph('Distributed / clustered apps', TD)],
    [Paragraph('macvlan', TDCode), Paragraph('Assigns real MAC address, appears as physical device', TD), Paragraph('Legacy apps needing direct net', TD)],
]
tn = Table(net_data, colWidths=[28*mm, 96*mm, 56*mm])
tn.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), TEAL_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 8.5),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
]))
story.append(tn)
story.append(SP(8))

h2('Network commands')
cmd_table([
    ('List all networks',             'docker network ls'),
    ('Create custom bridge network',  'docker network create mynet'),
    ('Create with specific driver',   'docker network create --driver bridge mynet'),
    ('Connect container to network',  'docker network connect mynet <container>'),
    ('Disconnect container',          'docker network disconnect mynet <container>'),
    ('Inspect network config',        'docker network inspect mynet'),
    ('Remove a network',              'docker network rm mynet'),
    ('Remove all unused networks',    'docker network prune'),
])
note('On a custom bridge network, containers can reach each other by container NAME (e.g., db:5432). The default bridge network does NOT support DNS by name — you must use IP addresses.')

h2('Container-to-container communication example')
code(
    '# 1. Create a custom network',
    'docker network create myapp-net',
    '',
    '# 2. Start containers on the same network',
    'docker run -d --name db --network myapp-net postgres',
    'docker run -d --name web --network myapp-net -p 80:80 nginx',
    '',
    '# 3. Inside "web" container, reach "db" by NAME:',
    '#    psql -h db -U user mydb    ← "db" resolves to db container IP',
)
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 10. REGISTRY
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('10 — Registry & DockerHub', AMBER, AMBER_LIGHT)

cmd_table([
    ('Login to DockerHub',             'docker login'),
    ('Login with username',            'docker login -u myusername'),
    ('Logout (remove credentials)',    'docker logout'),
    ('Search DockerHub',               'docker search nginx'),
    ('Pull image from DockerHub',      'docker pull nginx:latest'),
    ('Tag image for push',             'docker tag myapp:v1 user/myapp:v1'),
    ('Push to DockerHub',              'docker push user/myapp:v1'),
])
h2('Image naming convention')
code(
    'username/image_name:tag',
    '   ↑           ↑        ↑',
    'DockerHub   repo name  version tag',
    '',
    'Examples:',
    '  python:3.11-slim         # official image, no username',
    '  nginx:latest             # official, latest tag (avoid in prod!)',
    '  myuser/myapp:v2.1.0     # your image, pinned version',
)
note('Always pin versions in production: python:3.11.6-slim not python:latest. :latest can change unexpectedly and break your build.')

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 11. DOCKER COMPOSE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('11 — Docker Compose', PURPLE, PURPLE_LIGHT)

cmd_table([
    ('Start all services (foreground)',   'docker compose up'),
    ('Start all services (detached)',     'docker compose up -d'),
    ('Stop and remove containers',        'docker compose down'),
    ('Stop and remove + volumes',         'docker compose down -v'),
    ('Stream all service logs',           'docker compose logs -f'),
    ('Rebuild images then start',         'docker compose up --build'),
    ('List running services',             'docker compose ps'),
    ('Scale a service to N instances',    'docker compose up --scale web=3'),
    ('Run one-off command in service',    'docker compose run web python migrate.py'),
    ('Shell into a running service',      'docker compose exec web bash'),
    ('Rebuild images without starting',   'docker compose build'),
])
story.append(SP(6))
h2('Complete docker-compose.yml example')
code(
    'version: "3.9"',
    '',
    'services:',
    '  web:',
    '    build: .                       # build from Dockerfile here',
    '    ports:',
    '      - "8000:8000"',
    '    environment:',
    '      - DATABASE_URL=postgresql://db/mydb',
    '    volumes:',
    '      - .:/app                     # bind mount for dev',
    '    depends_on:',
    '      db:',
    '        condition: service_healthy # wait for DB ready',
    '    restart: unless-stopped',
    '    networks:',
    '      - backend',
    '',
    '  db:',
    '    image: postgres:15',
    '    environment:',
    '      POSTGRES_DB: mydb',
    '      POSTGRES_USER: user',
    '      POSTGRES_PASSWORD: pass',
    '    volumes:',
    '      - pgdata:/var/lib/postgresql/data',
    '    healthcheck:',
    '      test: ["CMD-SHELL","pg_isready -U user"]',
    '      interval: 5s',
    '      retries: 5',
    '    networks:',
    '      - backend',
    '',
    'volumes:',
    '  pgdata:                          # declare named volume',
    '',
    'networks:',
    '  backend:',
    '    driver: bridge',
)
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 12. FULL LIFECYCLE + SYSTEM
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('12 — Full Lifecycle & System Commands', GRAY, GRAY_LIGHT)

h2('Dev-to-production workflow')
story.append(FlowDiagram([
    ('Write\nDockerfile','write instructions', GRAY, GRAY_LIGHT),
    ('docker build','build image locally', BLUE, BLUE_LIGHT),
    ('docker run','test locally', GREEN, GREEN_LIGHT),
    ('docker push','push to registry', TEAL, TEAL_LIGHT),
    ('docker pull\n+ run','deploy to prod', PURPLE, PURPLE_LIGHT),
], W-2*MARGIN))
story.append(SP(8))

h2('System-level commands')
cmd_table([
    ('Docker version info',              'docker version'),
    ('Docker system info (daemon)',       'docker info'),
    ('Disk usage by images/containers',  'docker system df'),
    ('Remove stopped containers + dangling images + unused networks + build cache',
     'docker system prune'),
    ('Also remove all unused images',    'docker system prune -a'),
    ('Also remove volumes',              'docker system prune -a --volumes'),
])
story.append(SP(6))

h2('Security checklist')
checklist = [
    'Use USER to run as non-root inside container',
    'Run containers with --read-only for immutable filesystem',
    'Use --no-new-privileges flag to block privilege escalation',
    'Scan images: docker scout cves <image>',
    'Pin base image versions — never use :latest in production',
    'Use slim or distroless images to minimise attack surface',
    'Never mount Docker socket (/var/run/docker.sock) unless necessary',
    'Use Docker secrets for sensitive data, not ENV variables',
    'Enable Content Trust: export DOCKER_CONTENT_TRUST=1',
    'Limit capabilities: --cap-drop ALL --cap-add <needed>',
]
for item in checklist:
    story.append(Paragraph(f'<font color="{GREEN.hexval()}">✓</font>  {item}', Body))
story.append(SP(8))

h2('.dockerignore — always include')
code(
    '.git',
    '.gitignore',
    '.env',
    'node_modules',
    '__pycache__',
    '*.pyc',
    '.pytest_cache',
    '.coverage',
    'dist',
    'build',
    '*.log',
    'README.md',
    'docker-compose*.yml',
)
note('.dockerignore prevents files from being sent to the build context. Smaller context = faster build. It follows the same syntax as .gitignore.')
story.append(PageBreak())

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# QUICK REFERENCE TABLE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
section('Quick Reference — Every Command', BLUE, BLUE_LIGHT)

all_cmds = [
    [Paragraph('Category', TH), Paragraph('Command', TH), Paragraph('What it does', TH)],
    # Images
    [Paragraph('Images', TD), Paragraph('docker images', TDCode), Paragraph('List all local images', TD)],
    [Paragraph('', TD), Paragraph('docker pull <img>[:tag]', TDCode), Paragraph('Download image from registry', TD)],
    [Paragraph('', TD), Paragraph('docker build -t name:tag .', TDCode), Paragraph('Build image from Dockerfile', TD)],
    [Paragraph('', TD), Paragraph('docker build --no-cache -t name .', TDCode), Paragraph('Build without using layer cache', TD)],
    [Paragraph('', TD), Paragraph('docker rmi <image>', TDCode), Paragraph('Delete local image', TD)],
    [Paragraph('', TD), Paragraph('docker image prune', TDCode), Paragraph('Remove dangling images', TD)],
    [Paragraph('', TD), Paragraph('docker image prune -a', TDCode), Paragraph('Remove all unused images', TD)],
    [Paragraph('', TD), Paragraph('docker history <image>', TDCode), Paragraph('Show all layers + sizes', TD)],
    [Paragraph('', TD), Paragraph('docker tag src user/img:tag', TDCode), Paragraph('Tag image for pushing', TD)],
    [Paragraph('', TD), Paragraph('docker save img > file.tar', TDCode), Paragraph('Export image to file', TD)],
    [Paragraph('', TD), Paragraph('docker load < file.tar', TDCode), Paragraph('Import image from file', TD)],
    # Containers
    [Paragraph('Containers', TD), Paragraph('docker run <image>', TDCode), Paragraph('Create and run container', TD)],
    [Paragraph('', TD), Paragraph('docker run -d <image>', TDCode), Paragraph('Run detached (background)', TD)],
    [Paragraph('', TD), Paragraph('docker run -it <img> bash', TDCode), Paragraph('Interactive shell', TD)],
    [Paragraph('', TD), Paragraph('docker ps', TDCode), Paragraph('List running containers', TD)],
    [Paragraph('', TD), Paragraph('docker ps -a', TDCode), Paragraph('List all containers', TD)],
    [Paragraph('', TD), Paragraph('docker start|stop <name>', TDCode), Paragraph('Start / stop container', TD)],
    [Paragraph('', TD), Paragraph('docker restart <name>', TDCode), Paragraph('Restart container', TD)],
    [Paragraph('', TD), Paragraph('docker pause|unpause <name>', TDCode), Paragraph('Pause / resume container', TD)],
    [Paragraph('', TD), Paragraph('docker rm <name>', TDCode), Paragraph('Remove container', TD)],
    [Paragraph('', TD), Paragraph('docker rm -f <name>', TDCode), Paragraph('Force remove running container', TD)],
    # Debug
    [Paragraph('Debug', TD), Paragraph('docker logs -f <name>', TDCode), Paragraph('Stream live logs', TD)],
    [Paragraph('', TD), Paragraph('docker logs --tail 50 <name>', TDCode), Paragraph('Last 50 log lines', TD)],
    [Paragraph('', TD), Paragraph('docker exec -it <name> bash', TDCode), Paragraph('Shell into container', TD)],
    [Paragraph('', TD), Paragraph('docker inspect <name>', TDCode), Paragraph('Full JSON metadata', TD)],
    [Paragraph('', TD), Paragraph('docker stats', TDCode), Paragraph('Live CPU / RAM stats', TD)],
    [Paragraph('', TD), Paragraph('docker top <name>', TDCode), Paragraph('Processes in container', TD)],
    [Paragraph('', TD), Paragraph('docker diff <name>', TDCode), Paragraph('Filesystem changes', TD)],
    [Paragraph('', TD), Paragraph('docker cp <name>:/path ./', TDCode), Paragraph('Copy file from container', TD)],
    [Paragraph('', TD), Paragraph('docker port <name>', TDCode), Paragraph('Show port mappings', TD)],
    # Volumes
    [Paragraph('Volumes', TD), Paragraph('docker volume create <name>', TDCode), Paragraph('Create named volume', TD)],
    [Paragraph('', TD), Paragraph('docker volume ls', TDCode), Paragraph('List volumes', TD)],
    [Paragraph('', TD), Paragraph('docker volume inspect <name>', TDCode), Paragraph('Inspect volume', TD)],
    [Paragraph('', TD), Paragraph('docker volume rm <name>', TDCode), Paragraph('Delete volume', TD)],
    [Paragraph('', TD), Paragraph('docker volume prune', TDCode), Paragraph('Remove unused volumes', TD)],
    # Networks
    [Paragraph('Networks', TD), Paragraph('docker network ls', TDCode), Paragraph('List all networks', TD)],
    [Paragraph('', TD), Paragraph('docker network create <name>', TDCode), Paragraph('Create network', TD)],
    [Paragraph('', TD), Paragraph('docker network connect <net> <c>', TDCode), Paragraph('Attach container to network', TD)],
    [Paragraph('', TD), Paragraph('docker network inspect <name>', TDCode), Paragraph('Inspect network config', TD)],
    [Paragraph('', TD), Paragraph('docker network rm <name>', TDCode), Paragraph('Remove network', TD)],
    [Paragraph('', TD), Paragraph('docker network prune', TDCode), Paragraph('Remove unused networks', TD)],
    # Registry
    [Paragraph('Registry', TD), Paragraph('docker login', TDCode), Paragraph('Login to DockerHub', TD)],
    [Paragraph('', TD), Paragraph('docker logout', TDCode), Paragraph('Logout', TD)],
    [Paragraph('', TD), Paragraph('docker push user/img:tag', TDCode), Paragraph('Push image to registry', TD)],
    [Paragraph('', TD), Paragraph('docker search <term>', TDCode), Paragraph('Search DockerHub', TD)],
    # System
    [Paragraph('System', TD), Paragraph('docker version', TDCode), Paragraph('Version info', TD)],
    [Paragraph('', TD), Paragraph('docker info', TDCode), Paragraph('Daemon system info', TD)],
    [Paragraph('', TD), Paragraph('docker system df', TDCode), Paragraph('Disk usage', TD)],
    [Paragraph('', TD), Paragraph('docker system prune', TDCode), Paragraph('Remove all unused resources', TD)],
    [Paragraph('', TD), Paragraph('docker system prune -a', TDCode), Paragraph('Also remove unused images', TD)],
]
tq = Table(all_cmds, colWidths=[28*mm, 82*mm, 70*mm])
tq.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), BLUE_LIGHT),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, BG]),
    ('GRID', (0,0), (-1,-1), 0.3, BORDER),
    ('FONTSIZE', (0,0), (-1,-1), 8),
    ('TOPPADDING', (0,0), (-1,-1), 3),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
]))
story.append(tq)

# ── Build PDF ──────────────────────────────────────────────────────────
doc = SimpleDocTemplate(
    '/mnt/user-data/outputs/Docker_Design_Guide.pdf',
    pagesize=A4,
    leftMargin=MARGIN, rightMargin=MARGIN,
    topMargin=16*mm, bottomMargin=14*mm,
    title='Docker Visual Guide — Complete Reference',
    author='Docker Notes',
)
doc.build(story, onFirstPage=add_header_footer, onLaterPages=add_header_footer)
print("PDF created successfully.")