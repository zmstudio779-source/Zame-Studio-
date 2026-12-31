"""Build an editable director's pack, or concatenate ordered clips locally."""
from pathlib import Path
import argparse,json,subprocess,shutil
p=argparse.ArgumentParser()
p.add_argument('brief',type=Path)
p.add_argument('--media',type=Path)
p.add_argument('--out',type=Path,default=Path('out'))
a=p.parse_args()
data=json.loads(a.brief.read_text(encoding='utf-8-sig'))
out=a.out.resolve()
out.mkdir(exist_ok=True,parents=True)
w,h={'16:9':(1920,1080),'9:16':(1080,1920),'1:1':(1080,1080)}[data['aspect']]
t=0
srt=[]
board=['# '+data['title'],'',data['style'],'']
args=[]
filters=[]
streams=''
def stamp(t):
 return f'{t//3600:02}:{t//60%60:02}:{t%60:02},000'
assert data['shots'],'Empty shot list'
for i,shot in enumerate(data['shots'],1):
 d=shot['seconds']
 if type(d)!=int or d<1: raise ValueError('Use positive whole seconds')
 name=f'{i:02}.mp4'
 board.extend([f"## {name} · {t}–{t+d}s",shot['action'],shot['camera'],shot['line'],''])
 if shot['line']:srt.append(f"{len(srt)+1}\n{stamp(t)} --> {stamp(t+d)}\n{shot['line']}\n")
 (out/f'{i:02}.txt').write_text(f"{data['aspect']}, {d}s. {data['style']} {shot['action']} {shot['camera']} English dialogue: {shot['line'] or 'None'}. No burned-in text. Keep faces, props and clothing consistent.",encoding='utf8')
 t+=d
 if not a.media:continue
 f=(a.media/name).resolve()
 if not f.exists():raise SystemExit(f'Missing {f}')
 probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(f)]))['streams']
 v=next(x for x in probe if x['codec_type']=='video')
 if float(v.get('duration',d))+0.05<d:raise SystemExit(f'{name} shorter than {d}s')
 j=i-1
 args+=['-i',str(f)]
 filters.append(f'[{j}:v]setpts=PTS-STARTPTS,fps=30,trim=duration={d},scale={w}:{h}:force_original_aspect_ratio=decrease:force_divisible_by=2,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[v{j}]')
 src=f'[{j}:a]aresample=48000' if any(x['codec_type']=='audio' for x in probe) else 'anullsrc=r=48000:cl=stereo'
 filters.append(f'{src},aformat=channel_layouts=stereo,apad,atrim=duration={d},asetpts=PTS-STARTPTS[a{j}]')
 streams+=f'[v{j}][a{j}]'
(out/'storyboard.md').write_text('\n'.join(board),encoding='utf8')
(out/'captions.srt').write_text('\n'.join(srt),encoding='utf8')
if a.media:
 filters.append(streams+f'concat=n={len(data["shots"])}:v=1:a=1[v][a]')
 subprocess.run(['ffmpeg','-v','error','-n',*args,'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-crf','18','-c:a','aac','-movflags','+faststart',str(out/'film.mp4')],check=True)
print(len(data['shots']),'shots,',t,'seconds')
