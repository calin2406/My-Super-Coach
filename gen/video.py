#!/usr/bin/env python3
"""Vídeo vertical 1080x1920 a partir de um carrossel.
Uso: python3 gen/video.py <pasta_do_carrossel> <saida.mp4> [musica.mp3]
Cada foto fica 3 s (a capa 3,5 s) com zoom lento, em fundo branco.
"""
import os, sys, subprocess, glob, tempfile
from PIL import Image

def main(folder, out, music=None):
    slides = sorted(glob.glob(os.path.join(folder, '0*.jpg')))
    tmp = tempfile.mkdtemp(); parts = []
    for i, s in enumerate(slides):
        bg = Image.new('RGB', (1080, 1920), 'white'); im = Image.open(s)
        bg.paste(im, (0, (1920 - im.height) // 2)); p = os.path.join(tmp, f'{i}.png'); bg.save(p)
        dur = 3.5 if i == 0 else 3.0; fr = int(dur * 30); v = os.path.join(tmp, f'{i}.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', p, '-vf',
                        f"scale=2160:3840,zoompan=z='min(zoom+0.0006,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30",
                        '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', v], check=True)
        parts.append(v)
    lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    silent = os.path.join(tmp, 's.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
    if music and os.path.exists(music):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-stream_loop', '-1', '-i', music, '-shortest',
                        '-af', 'afade=t=out:st=17:d=1.5,volume=0.8', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', out], check=True)
    else:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
                        '-shortest', '-c:v', 'copy', '-c:a', 'aac', out], check=True)
    print(out)

if __name__ == '__main__':
    main(*sys.argv[1:])
