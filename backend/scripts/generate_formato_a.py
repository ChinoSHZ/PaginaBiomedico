import sys
import json
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Table, TableStyle,
                                 Paragraph, Spacer, HRFlowable, PageBreak,
                                 BaseDocTemplate, Frame, PageTemplate,
                                 NextPageTemplate)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

PURPLE   = colors.HexColor('#7B3FA0')
PURPLE_L = colors.HexColor('#C9A0DC')
WHITE    = colors.white
BLACK    = colors.black
GRAY_LINE= colors.HexColor('#CCCCCC')
GRAY_TEXT= colors.HexColor('#444444')
GRAY_BG  = colors.HexColor('#EBEBEB')
GRAY_WM  = colors.HexColor('#D5D5D5')

PAGE_W, PAGE_H = letter
L_MARGIN  = 1.5*cm
R_MARGIN  = 1.5*cm
T_MARGIN  = 1.2*cm
B_MARGIN  = 1.8*cm
CONTENT_W = PAGE_W - L_MARGIN - R_MARGIN

def draw_cover(c, doc):
    c.saveState()
    W, H = PAGE_W, PAGE_H
    c.setFillColor(GRAY_BG)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(PURPLE)
    c.rect(W-8, 0, 8, H, stroke=0, fill=1)
    c.setFillColor(PURPLE)
    c.setFont('Helvetica-Bold', 9)
    c.drawString(L_MARGIN, H-2.0*cm, 'CONTRATO ADMINISTRATIVO')
    c.drawString(L_MARGIN, H-2.0*cm-13, f'NO. {doc.d["num_contrato"]}')
    c.setStrokeColor(PURPLE)
    c.setLineWidth(0.8)
    c.line(L_MARGIN, H-3.0*cm, W-2.2*cm, H-3.0*cm)
    c.setFillColor(PURPLE)
    c.setFont('Helvetica-Bold', 16)
    invitro_x = W - 5.5*cm
    c.drawString(invitro_x, H-2.2*cm, 'InVitro')
    box_x = invitro_x + 3.8*cm
    box_y = H-2.5*cm
    c.setFillColor(PURPLE)
    c.roundRect(box_x, box_y, 1.1*cm, 0.75*cm, 4, stroke=0, fill=1)
    c.setFillColor(WHITE)
    c.setFont('Helvetica-Bold', 13)
    c.drawCentredString(box_x + 0.55*cm, box_y + 0.18*cm, 'DX')
    c.setFillColor(PURPLE)
    c.setFont('Helvetica-Bold', 60)
    c.drawCentredString(W/2 - 4, H-7.0*cm, 'FORMATO A')
    bx = L_MARGIN + 1.2*cm
    bw = W - L_MARGIN - R_MARGIN - 2.4*cm
    by = H-9.5*cm
    bh = 1.9*cm
    c.setStrokeColor(PURPLE)
    c.setLineWidth(1.5)
    c.setFillColor(WHITE)
    c.roundRect(bx, by, bw, bh, 14, stroke=1, fill=1)
    c.setFillColor(BLACK)
    c.setFont('Helvetica-Bold', 13)
    c.drawCentredString(W/2-4, by+bh/2+3,  'CALENDARIO DE')
    c.drawCentredString(W/2-4, by+bh/2-13, 'MANTENIMIENTO VÁLIDO')
    cx_w = L_MARGIN + 3.8*cm
    cy_w = H*0.23
    r    = 3.0*cm
    c.setStrokeColor(GRAY_WM)
    c.setLineWidth(9)
    p = c.beginPath()
    p.arc(cx_w-r, cy_w, cx_w+r, cy_w+2*r, startAng=0, extent=180)
    c.drawPath(p, stroke=1, fill=0)
    c.setLineWidth(11)
    c.line(cx_w-r*0.65, cy_w+r*0.25, cx_w+r*0.65, cy_w+r*1.7)
    c.line(cx_w+r*0.65, cy_w+r*0.25, cx_w-r*0.65, cy_w+r*1.7)
    c.saveState()
    c.setFillColor(GRAY_WM)
    c.setFont('Helvetica-Bold', 24)
    c.drawString(W*0.56, H*0.2, 'FORMATO')
    c.setFont('Helvetica-Bold', 68)
    c.drawString(W*0.63, H*0.08, 'A')
    c.restoreState()
    c.setStrokeColor(PURPLE)
    c.setLineWidth(0.7)
    c.line(L_MARGIN, 3.2*cm, W-2*cm, 3.2*cm)
    iy = 1.5*cm
    for xi, col, label in [
        (L_MARGIN,         PURPLE,                        'MEDICAL\nSERVICES'),
        (L_MARGIN+5.5*cm,  colors.HexColor('#333333'),    'LAB\nSUPPLY'),
        (L_MARGIN+11.0*cm, colors.HexColor('#004488'),    'MEDIC\nSUPPLY'),
    ]:
        c.setFillColor(col)
        c.roundRect(xi, iy, 1.1*cm, 1.1*cm, 4, stroke=0, fill=1)
        lines = label.split('\n')
        c.setFillColor(col)
        c.setFont('Helvetica-Bold', 8)
        for j, ln in enumerate(lines):
            c.drawString(xi+1.3*cm, iy+0.65*cm - j*10, ln)
    c.restoreState()

def draw_sidebar(c, doc):
    c.saveState()
    c.setFillColor(PURPLE)
    c.rect(PAGE_W-8, 0, 8, PAGE_H, stroke=0, fill=1)
    c.restoreState()

def S(size=8, bold=False, color=BLACK, align=TA_LEFT, leading=None):
    fn = 'Helvetica-Bold' if bold else 'Helvetica'
    return ParagraphStyle('_', fontSize=size, fontName=fn, textColor=color,
                          alignment=align, leading=leading or max(size*1.35,9),
                          wordWrap='LTR', spaceAfter=0, spaceBefore=0)

def cell(txt, **kw): return Paragraph(str(txt), S(**kw))

def sec_hdr(text):
    t = Table([[cell(f'<b>{text}</b>', size=8, bold=True, color=WHITE, align=TA_CENTER)]],
              colWidths=[CONTENT_W])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),PURPLE),
                            ('TOPPADDING',(0,0),(-1,-1),5),
                            ('BOTTOMPADDING',(0,0),(-1,-1),5)]))
    return t

def gtable(data, cw, extra=None):
    t = Table(data, colWidths=cw)
    cmds = [('GRID',(0,0),(-1,-1),0.5,GRAY_LINE),('VALIGN',(0,0),(-1,-1),'TOP'),
            ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
            ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6)] + (extra or [])
    t.setStyle(TableStyle(cmds))
    return t

def header_block(page_label, d):
    hdr = (f'LICITACIÓN PÚBLICA NACIONAL ELECTRÓNICA núm. {d["num_licitacion"]}<br/>'
           f'relativa a la prestación de los servicios de mantenimiento<br/>'
           f'preventivo y/o correctivo para <b>EQUIPO MÉDICO DE ALTA TECNOLOGÍA.</b>')
    logo = Paragraph('<font color="#7B3FA0"><b><font size="15">InVitro DX</font></b></font>',
                     S(14, align=TA_LEFT))
    hdr_t = Table([[logo, cell(hdr, size=7, align=TA_RIGHT)]],
                  colWidths=[CONTENT_W*0.28, CONTENT_W*0.72])
    hdr_t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),
                                ('TOPPADDING',(0,0),(-1,-1),0),
                                ('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    return [hdr_t, Spacer(1,2*mm), Paragraph(page_label, S(8, align=TA_RIGHT))]

def footer_icons(d):
    top = cell(
        f'RFC: {d["proveedor_rfc"]}  •  {d["proveedor_correo"]}  ■  '
        f'{d["proveedor_web"]}  ✆  {d["proveedor_telefono_corto"]}',
        size=6.5, color=GRAY_TEXT, align=TA_CENTER)
    bot = Table([
        [cell(f'Almacén: {d["proveedor_almacen"]}', size=6, color=GRAY_TEXT),
         cell(f'Corporativo: {d["proveedor_direccion"]}', size=6, color=GRAY_TEXT, align=TA_RIGHT)]
    ], colWidths=[CONTENT_W*0.5, CONTENT_W*0.5])
    bot.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    inner = Table([[top],[bot]], colWidths=[CONTENT_W*0.73],
                  style=TableStyle([('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
    ft = Table([
        [cell('🔧 <b>MEDICAL\nSERVICES</b>', size=7, color=PURPLE),
         cell('🧪 <b>LAB\nSUPPLY</b>',       size=7),
         cell('➕ <b>MEDIC\nSUPPLY</b>',      size=7, color=colors.HexColor('#004488')),
         inner]
    ], colWidths=[CONTENT_W*0.09, CONTENT_W*0.09, CONTENT_W*0.09, CONTENT_W*0.73])
    ft.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),
                             ('TOPPADDING',(0,0),(-1,-1),2),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
    return [HRFlowable(width=CONTENT_W, thickness=0.5, color=GRAY_LINE), Spacer(1,1*mm), ft]

def build(output_path, d):
    story = []
    story.append(NextPageTemplate('normal'))
    story.append(PageBreak())

    # ── Página datos ──────────────────────────────────────────────────
    story += header_block('Hoja 1 de 2', d)
    tt = Table([
        [cell('<b>FORMATO A</b>', size=12, bold=True, align=TA_CENTER)],
        [cell('<b>CALENDARIO DE MANTENIMIENTOS</b>', size=10, bold=True, align=TA_CENTER)],
        [cell(f'<b>PROCEDIMIENTO NO. {d["num_procedimiento"]}</b>', size=9, bold=True, align=TA_CENTER)],
        [cell(f'<b>CONTRATO ADMINISTRATIVO No. {d["num_contrato"]}</b>', size=9, bold=True, align=TA_CENTER)],
    ], colWidths=[CONTENT_W])
    tt.setStyle(TableStyle([('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    story += [Spacer(1,3*mm), tt, Spacer(1,2*mm)]

    story.append(sec_hdr('DATOS DEL ESTABLECIMIENTO DE SALUD'))
    story.append(gtable([
        [cell(f'<b>Nombre:</b> {d["hospital_nombre"]}', size=8),
         cell(f'<b>CLUES:</b> {d["hospital_clues"]}', size=8)],
        [cell(f'<b>Entidad federativa:</b> {d["hospital_entidad"]}', size=8),
         cell(f'<b>Localidad:</b> {d["hospital_localidad"]}', size=8)],
        [cell(f'<b>Dirección:</b> {d["hospital_direccion"]}', size=8),
         cell(f'<b>Teléfono:</b> {d["hospital_telefono"]}<br/>'
              f'<b>correo electrónico:</b><br/>{d["hospital_correo"]}', size=8)],
    ], [CONTENT_W*0.62, CONTENT_W*0.38]))
    story.append(Spacer(1,1*mm))

    story.append(sec_hdr('DATOS DEL PROVEEDOR'))
    story.append(gtable([
        [cell(f'Nombre del Proveedor:<br/><b>{d["proveedor_nombre"]}</b>', size=8, align=TA_CENTER),
         cell(f'Correo electrónico:<br/><b>{d["proveedor_correo"]}</b>', size=8, align=TA_CENTER)],
        [cell(f'Teléfono: <b>{d["proveedor_telefono"]}</b>', size=8, align=TA_CENTER),
         cell(f'Dirección: <b>{d["proveedor_direccion"]}</b>', size=8, align=TA_CENTER)],
    ], [CONTENT_W*0.5, CONTENT_W*0.5]))
    story.append(Spacer(1,1*mm))

    story.append(sec_hdr('DATOS DE IDENTIFICACIÓN DEL EQUIPO:'))
    story.append(gtable(
        [[cell(f'<b>{r[0]}</b>', size=8), cell(r[1], size=8)] for r in [
            ('Descripción:', d['equipo_descripcion']),
            ('Cantidad:',    d['equipo_cantidad']),
            ('Marca:',       d['equipo_marca']),
            ('Modelo:',      d['equipo_modelo']),
            ('Serie (s):',   d['equipo_serie']),
        ]],
        [CONTENT_W*0.22, CONTENT_W*0.78]))
    story.append(Spacer(1,1*mm))

    mh = Table([[
        cell('<b>DATOS PARA EL MANTENIMIENTO DEL EQUIPO</b>',
             size=8, bold=True, color=WHITE, align=TA_CENTER),
        cell('<b>DATOS A REQUISITAR POR EL LICITANTE ADJUDICADO</b>',
             size=8, bold=True, color=WHITE, align=TA_CENTER),
    ]], colWidths=[CONTENT_W*0.5, CONTENT_W*0.5])
    mh.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,-1),PURPLE),
        ('GRID',(0,0),(-1,-1),0.5,WHITE),
        ('TOPPADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),5),
        ('LEFTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(mh)
    story.append(gtable([
        [cell('Periodicidad del mantenimiento:', size=8),
         cell(f'<b><font color="#CC5500">{d["periodicidad"]}</font></b>', size=9)],
        [cell('Número total de mantenimientos a realizar:', size=8),
         cell(f'<b><font color="#CC5500">{d["total_mantenimientos"]} mantenimientos</font></b>', size=9)],
    ], [CONTENT_W*0.5, CONTENT_W*0.5]))
    story.append(Spacer(1,1*mm))

    story.append(sec_hdr('FECHAS DE MANTENIMIENTO PROPUESTAS'))
    cw = [CONTENT_W*0.16, CONTENT_W*0.16, CONTENT_W*0.34, CONTENT_W*0.34]
    chdr = Table([[
        cell('<b>Subpartida</b>', size=8, bold=True, color=WHITE, align=TA_CENTER),
        cell('<b>Número de\nMantenimiento</b>', size=8, bold=True, color=WHITE, align=TA_CENTER),
        cell('<b>Fecha límite para realizar\nel Mantenimiento</b>', size=8, bold=True, color=WHITE, align=TA_CENTER),
        cell('<b>Fecha(s) propuesta(s) Día-Mes-Año</b>', size=8, bold=True, color=WHITE, align=TA_CENTER),
    ]], colWidths=cw)
    chdr.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,-1),PURPLE_L),
        ('GRID',(0,0),(-1,-1),0.5,WHITE),
        ('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),('VALIGN',(0,0),(-1,-1),'MIDDLE'),
    ]))
    story.append(chdr)

    mantenimientos = d.get('mantenimientos', [])
    n = len(mantenimientos)
    if n > 0:
        fd = []
        for i, m in enumerate(mantenimientos):
            sub = cell(f'<b><font color="#7B3FA0">{d["subpartida"]}</font></b>',
                       size=10, bold=True, align=TA_CENTER) if i == 0 else cell('')
            fd.append([
                sub,
                cell(f'<b><font color="#7B3FA0">{i+1}</font></b>',
                     size=12, bold=True, align=TA_CENTER),
                cell(f'<b><font color="#CC5500">{m["fecha_limite"]}</font></b>',
                     size=9, bold=True, align=TA_CENTER),
                cell(m.get('fecha_propuesta', ''), size=9, align=TA_CENTER),
            ])
        ex = [
            ('GRID',(0,0),(-1,-1),0.5,GRAY_LINE),
            ('ALIGN',(0,0),(-1,-1),'CENTER'),
            ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
            ('TOPPADDING',(0,0),(-1,-1),3),
            ('BOTTOMPADDING',(0,0),(-1,-1),3),
        ]
        if n > 1:
            ex.append(('SPAN',(0,0),(0,n-1)))
        ft = Table(fd, colWidths=cw, rowHeights=[22]*n)
        ft.setStyle(TableStyle(ex))
        story.append(ft)

    story += [Spacer(1,4*mm)] + footer_icons(d)

    # ── Página firmas ─────────────────────────────────────────────────
    story.append(PageBreak())
    story += header_block('Hoja 2 de 2', d)
    story.append(Spacer(1,5*mm))

    firma_rep = Table([
        [cell('', size=8)],
        [cell('', size=8)],
        [cell('', size=8)],
        [cell(f'<b><u>{d["representante_nombre"]}</u></b>', size=9, bold=True, align=TA_CENTER)],
        [cell('<b>Nombre y firma del Representante del LICITANTE adjudicado</b>',
              size=9, bold=True, align=TA_CENTER)],
    ], colWidths=[CONTENT_W], rowHeights=[12,12,12,14,14])
    firma_rep.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.8,BLACK),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),
    ]))
    story.append(firma_rep)
    story.append(Spacer(1,1*mm))

    story.append(sec_hdr('VALIDACIÓN DEL SUPERVISOR DEL CONTRATO'))
    story.append(gtable([
        [cell(f'<b>Fecha de recepción del calendario:</b> {d["fecha_recepcion"]}', size=9)],
        [cell(f'<b>Fecha de validación del calendario:</b> {d["fecha_validacion"]}', size=9)],
    ], [CONTENT_W]))

    firmas = Table([[
        cell('<b>Nombre y firma del Supervisor de los servicios</b>',
             size=9, bold=True, align=TA_CENTER),
        cell('<b>Sello del establecimiento de salud</b>',
             size=9, bold=True, align=TA_CENTER),
    ]], colWidths=[CONTENT_W*0.55, CONTENT_W*0.45], rowHeights=[80])
    firmas.setStyle(TableStyle([
        ('BOX',(0,0),(-1,-1),0.8,BLACK),
        ('GRID',(0,0),(-1,-1),0.8,BLACK),
        ('VALIGN',(0,0),(-1,-1),'BOTTOM'),
        ('TOPPADDING',(0,0),(-1,-1),4),
        ('BOTTOMPADDING',(0,0),(-1,-1),10),
    ]))
    story.append(firmas)
    story += [Spacer(1,6*mm)] + footer_icons(d)

    # ── Build ─────────────────────────────────────────────────────────
    doc = BaseDocTemplate(
        output_path, pagesize=letter,
        leftMargin=L_MARGIN, rightMargin=R_MARGIN+8,
        topMargin=T_MARGIN,  bottomMargin=B_MARGIN,
    )
    doc.d = d
    cover_frame  = Frame(L_MARGIN, B_MARGIN, CONTENT_W, PAGE_H-T_MARGIN-B_MARGIN, id='cover')
    normal_frame = Frame(L_MARGIN, B_MARGIN, CONTENT_W, PAGE_H-T_MARGIN-B_MARGIN, id='main')
    doc.addPageTemplates([
        PageTemplate(id='cover',  frames=[cover_frame],  onPage=draw_cover),
        PageTemplate(id='normal', frames=[normal_frame], onPage=draw_sidebar),
    ])
    doc.build(story)

if __name__ == '__main__':
    data = json.loads(sys.stdin.read())
    output = sys.argv[1] if len(sys.argv) > 1 else '/tmp/formato_a.pdf'
    build(output, data)
    print('OK')