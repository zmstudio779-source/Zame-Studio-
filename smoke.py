"""Offline integration check. Requires Python, ffmpeg, ffprobe."""
from pathlib import Path
import tempfile, subprocess, json, sys
root=Path(__file__).resolve().parent
brief=root/'examples/daily.json'
shots=json.loads(brief.read_text(encoding='utf8'))['shots']
with tempfile.TemporaryDirectory() as folder:
    t=Path(folder)
    for i,shot in enumerate(shots,1):
        args=['ffmpeg','-loglevel','error','-f','lavfi','-i',f'color=c=0x{i*30:02x}6677:s=320x180:r=30']
        if i%2:
            args+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
        subprocess.run([*args,'-t',str(shot['seconds']),str(t/f'{i:02}.mp4')],check=True)
    subprocess.run([sys.executable,str(root/'zame.py'),str(brief),'--media',folder,'--out',str(t/'test')],check=True)
    data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(t/'test/film.mp4')]))
    video,audio=data['streams']
    assert (video['width'],video['height'],video['r_frame_rate'])==(1920,1080,'30/1')
    assert all(abs(float(x['duration'])-30)<.05 for x in (video,audio))
    for sample in (root/'examples/demo').iterdir():
        assert sample.read_text(encoding='utf8')==(t/'test'/sample.name).read_text(encoding='utf8')
    print('OK 1080p / 30 fps / 30 s / audio / sample files')
