import os, sys
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lib', 'GOTOKU_FFC.pretty')
# usage: make_ffc_footprints.py [output .pretty folder]
# Footprints made from the manufacturers' drawings (dimensions in mm).
def pad(num, x, y, w, h, shape='rect'):
    return f'  (pad "{num}" smd {shape} (at {x:.4f} {y:.4f}) (size {w} {h}) (layers "F.Cu" "F.Paste" "F.Mask"))\n'
def line(x1,y1,x2,y2,layer,w):
    return f'  (fp_line (start {x1:.3f} {y1:.3f}) (end {x2:.3f} {y2:.3f}) (stroke (width {w}) (type solid)) (layer "{layer}"))\n'
def rect(x1,y1,x2,y2,layer,w):
    return f'  (fp_rect (start {x1:.3f} {y1:.3f}) (end {x2:.3f} {y2:.3f}) (stroke (width {w}) (type solid)) (fill none) (layer "{layer}"))\n'
def text(kind, val, x, y, layer, hide=False):
    h=' hide' if hide else ''
    return f'  (fp_text {kind} "{val}" (at {x} {y}) (layer "{layer}"){h} (effects (font (size 0.8 0.8) (thickness 0.12))))\n'

# HDGC 1.0K-N-8PB (LCSC C2915554), vertical, 1.0 mm pitch, staggered.
# Drawing: rows 1.24/1.25 x 0.40 (width measured from the to-scale drawing),
# outer extent 3.49, pin 1 in the lower row, last pin in the upper row,
# fitting nails 1.80 x 2.00, inner edge 1.70 from the end pin, body 15.15 x 2.00.
n=8; A=n-1
s='(footprint "HDGC_1.0K-N-08PB_1x08_P1.00mm_Vertical" (version 20221018) (generator pcbnew)\n  (layer "F.Cu")\n'
s+='  (descr "HDGC 1.0K-N-8PB FFC/FPC connector, 1.0 mm pitch, vertical, staggered pins, LCSC C2915554")\n'
s+='  (attr smd)\n'
s+=text('reference','REF**',0,-2.8,'F.SilkS')+text('value','1.0K-N-8PB',0,2.8,'F.Fab')
for k in range(1,n+1):
    x=-A/2+(k-1)
    if k%2==1: s+=pad(k,x, 1.745-1.25/2,0.40,1.25)
    else:      s+=pad(k,x,-1.745+1.24/2,0.40,1.24)
mpx=A/2+1.70+0.90
s+=pad('MP',-mpx,0,1.80,2.00); s+=pad('MP',mpx,0,1.80,2.00)
bw=7.575
s+=rect(-bw,-1.0,bw,1.0,'F.Fab',0.1)
s+=rect(-bw-0.25,-1.995,bw+0.25,1.995,'F.CrtYd',0.05)
# silk: body ends outside the fitting nails, and a pin-1 mark below pin 1
for sx in (-1,1):
    s+=line(sx*bw,-1.0,sx*bw,1.0,'F.SilkS',0.12)
x1=-A/2
s+=line(x1-0.75,0.5,x1-0.75,1.7,'F.SilkS',0.15)
s+=')\n'
open(OUTDIR+'/HDGC_1.0K-N-08PB_1x08_P1.00mm_Vertical.kicad_mod','w').write(s)

# JUSHUO AFA07-S08FCA-00 (LCSC C262714), right angle, bottom contact, slide lock.
# Drawing: pads 0.60 x 1.80 at 1.00 pitch, fitting nails 2.60 x 3.00,
# nail outer edge 3.65 from pin 1, nail bottom 4.57 from the pad top.
# Body: housing from the pad front edge (+0.90) to +6.20 (latch closed), +7.85 open; width 15.00.
s='(footprint "JUSHUO_AFA07-S08FCA-00_1x08_P1.00mm_Horizontal" (version 20221018) (generator pcbnew)\n  (layer "F.Cu")\n'
s+='  (descr "JUSHUO AFA07-S08FCA-00 FFC/FPC connector, 1.0 mm pitch, right angle, bottom contact, LCSC C262714. Cable enters from +Y")\n'
s+='  (attr smd)\n'
s+=text('reference','REF**',0,-2.0,'F.SilkS')+text('value','AFA07-S08FCA-00',0,4.0,'F.Fab')
for k in range(1,n+1):
    s+=pad(k,-A/2+(k-1),0,0.60,1.80)
mx=A/2+3.65-1.30; my=-0.90+4.57-1.50
s+=pad('MP',-mx,my,2.60,3.00); s+=pad('MP',mx,my,2.60,3.00)
s+=rect(-7.5,0.90,7.5,6.20,'F.Fab',0.1)
s+=line(-7.5,6.20,-7.5,7.85,'F.Fab',0.1)+line(7.5,6.20,7.5,7.85,'F.Fab',0.1)+line(-7.5,7.85,7.5,7.85,'F.Fab',0.1)
s+=rect(-7.75,-1.15,7.75,8.10,'F.CrtYd',0.05)
s+=line(-7.5,4.0,-7.5,6.20,'F.SilkS',0.12)+line(7.5,4.0,7.5,6.20,'F.SilkS',0.12)
s+=line(-A/2-0.5,-1.3,-A/2+0.5,-1.3,'F.SilkS',0.12)
s+=')\n'
open(OUTDIR+'/JUSHUO_AFA07-S08FCA-00_1x08_P1.00mm_Horizontal.kicad_mod','w').write(s)
