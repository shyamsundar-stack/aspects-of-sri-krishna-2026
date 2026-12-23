"""
The printed sheet for the person running the two live streams (Krishna seminar and
Peace conference), one box per day. Same layout as the Chidagni 2026 sheet.

    python make_tech_sheet.py tech-sheet.local.json tech-sheet.pdf

The JSON and the PDF hold live stream keys: both are git-ignored. Never commit them.
"""
import json
import sys
from xml.sax.saxutils import escape as x

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

data = json.load(open(sys.argv[1], encoding='utf-8'))
missing = [f"day {d['n']}: {k}" for d in data['days'] for k, v in d.items() if v == 'REPLACE_ME']
if missing:
    sys.exit('Fill these first: ' + ', '.join(missing))

INK, BAND, EDGE = colors.HexColor('#2B1F66'), colors.HexColor('#ECEAF8'), colors.HexColor('#A9A3DA')
base = ParagraphStyle('b', fontName='Helvetica', fontSize=8.9, leading=11.3)
bold = ParagraphStyle('h', parent=base, fontName='Helvetica-Bold', fontSize=11, leading=13, textColor=INK)
title = ParagraphStyle('t', parent=base, fontName='Helvetica-Bold', fontSize=16, leading=20, alignment=1)
small = ParagraphStyle('s', parent=base, fontSize=8.4, leading=10.8)
mono = lambda s: f'<font face="Courier">{x(s)}</font>'

story = [Paragraph(x(data['title']), title), Spacer(1, 3),
         Paragraph(x(data['subtitle']), small)]
line = f"YouTube channel: <b>{x(data['channel'])}</b> · Channel ID: {mono(data['channel_id'])}"
if data.get('facebook'):
    line += f" · Facebook: <b>{x(data['facebook'])}</b> (goes live automatically when the stream starts)"
story += [Paragraph(line, small),
          Spacer(1, 6)]

for d in data['days']:
    vid = d['video_id']
    rows = [[Paragraph(f"Day {d['n']} — {x(d['date'])} — go live {x(d['go_live'])} IST", bold)],
            [Paragraph('<b>Programme:</b> ' + x(d['programme']), base)],
            [Paragraph('<b>YouTube watch URL:</b> ' + mono('https://www.youtube.com/watch?v=' + vid) +
                       '&nbsp;&nbsp;<b>Video ID:</b> ' + mono(vid) +
                       ('<br/><i>Careful: this video ID starts with a hyphen — select the whole ID when copying.</i>'
                        if vid.startswith('-') else ''), base)],
            [Paragraph('<b>Website player:</b> ' + mono(d['website_player']), base)],
            [Paragraph('<b>Restream event:</b> ' + x(d['restream_name']) + '<br/>' + mono(d['restream_event']), base)],
            [Paragraph('<b>RTMP URL:</b> ' + mono(data['rtmp_url']), base)],
            [Paragraph('<b>Stream key:</b> ' + mono(d['stream_key']), base)]]
    t = Table(rows, colWidths=[180 * mm])
    t.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 0.6, EDGE), ('LINEBELOW', (0, 0), (-1, 0), 0.6, EDGE),
        ('BACKGROUND', (0, 0), (-1, 0), BAND),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('TOPPADDING', (0, 0), (-1, -1), 2.1),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2.1)]))
    story += [KeepTogether(t), Spacer(1, 3.5)]

zoom = 'https://us02web.zoom.us/j/87692135267?pwd=UmNlTGhVVkhBdHpMM05aWkNSUXRwZz09'
story += [KeepTogether([
    Paragraph('<b>Zoom (same link both days):</b> ' + mono(zoom) +
              '<br/>Meeting ID: <b>876 9213 5267</b>&nbsp;&nbsp;|&nbsp;&nbsp;Meeting password: <b>Krishna</b>', small),
    Spacer(1, 4),
    Paragraph('<b>Before the day:</b> do a short test with the encoder and Restream, using a private test event, not these two. If you only have one, test your internet and OBS picture without going live.', small), Spacer(1, 4),
    Paragraph("<b>Start:</b> in OBS go to Settings &gt; Stream, choose Service: <b>Restream.io</b>, sign in and select that day's event; no key needed. Fallback: Service: Custom, with the RTMP URL and that day's stream key above. Each day has its OWN key.", small), Spacer(1, 4),
    Paragraph('<b>Check it is live:</b> open that day\'s YouTube link. If it still says "upcoming" a minute after you start, open YouTube Studio &gt; Create &gt; Go live &gt; Manage, choose that day\'s stream and press <b>Go live</b>. Then check the website player.', small), Spacer(1, 4),
    Paragraph('<b>Tea and lunch breaks:</b> keep the encoder running and show a holding slide. Do not stop the stream until the National Anthem is over: an ended YouTube stream cannot be restarted on the same link.', small), Spacer(1, 4),
    Paragraph('<b>Do NOT</b> create a new broadcast, choose "Create new event post" in Restream, or use Zoom\'s "Live on YouTube" button. Each makes a different link, and the website would show an empty player.', small), Spacer(1, 4),
    Paragraph('<b>End:</b> stop the encoder, then check on YouTube that the stream has ended. If it has not, press <b>End stream</b> in YouTube Studio.', small), Spacer(1, 4),
    Paragraph('<b>Zoom sound:</b> check the voice level from the hall before 9:15 am each day.', small), Spacer(1, 4),
    Paragraph('<b>This sheet contains live credentials. Do not photograph, share or leave it at the venue.</b>', small), Spacer(1, 4),
])]

SimpleDocTemplate(sys.argv[2], pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                  topMargin=9 * mm, bottomMargin=8 * mm,
                  title=data['title'], author='SVMF').build(story)
print('wrote', sys.argv[2])
