# Junta anim/q_####.png num MP4 (H.264) usando o próprio Blender, em segundo plano:
#   blender -b --python montar_video.py
import bpy, os
P = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(P, 'anim')
files = sorted(f for f in os.listdir(A) if f.startswith('q_') and f.endswith('.png'))
sc = bpy.context.scene
ed = sc.sequence_editor_create()
col = getattr(ed, 'strips', None) or getattr(ed, 'sequences')
st = col.new_image(name='quadros', filepath=os.path.join(A, files[0]), channel=1, frame_start=1)
for f in files[1:]:
    st.elements.append(f)
sc.frame_start, sc.frame_end = 1, len(files)
r = sc.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, 100
r.fps = 30
sc.view_settings.view_transform = 'Standard'   # os PNGs já saíram com AgX aplicado
im = r.image_settings
if hasattr(im, 'media_type'):
    try: im.media_type = 'VIDEO'
    except Exception: pass
im.file_format = 'FFMPEG'
ff = r.ffmpeg
ff.format = 'MPEG4'
ff.codec = 'H264'
try: ff.constant_rate_factor = 'HIGH'
except Exception: pass
try: ff.ffmpeg_preset = 'GOOD'
except Exception: pass
ff.audio_codec = 'NONE'
r.filepath = os.path.join(P, 'bomba_corte_')
bpy.ops.render.render(animation=True)
print('VIDEO PRONTO', len(files))
