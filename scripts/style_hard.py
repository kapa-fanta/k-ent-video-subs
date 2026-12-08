from PIL import Image,ImageFont,ImageDraw,ImageFilter,ImageChops
from pathlib import Path
import os,json,subprocess as sp
os.chdir(Path(__file__).resolve().parent)
D=Path('style_v3'); D.mkdir(exist_ok=True); cues=json.loads(Path('timings.json').read_text('utf8')); white=(255,255,255)
# phrase,font,weight,outline,shear,top/bottom fill
K='simkai.ttf';B='msyhbd.ttc';S='simsun.ttc'
rows=[[('如果我们心意相通',K,0,1.1,0,white,white)], [('我们随时都愿意挑战。',B,.45,2.9,.11,(255,235,240),(255,219,224))],[('始终不曾消退的，是',S,0,1.1,.13,white,white),('对济州岛的向往',K,.8,1.3,0,(199,31,24),(255,60,22))],[('济州岛，我们一定去！',B,.55,2.3,0,(178,211,235),white)],[('结果，',K,.35,1.3,0,white,white),('半夜里……',K,.35,1.3,0,(255,247,231),(255,210,151))]]
def part(s,fn,bold,ol,k,top,bot):
 f=ImageFont.truetype(str((Path(os.environ['WINDIR'])/'Fonts')/fn),152); box=f.getbbox(s); m=Image.new('L',(box[2]-box[0]+32,box[3]-box[1]+32)); ImageDraw.Draw(m).text((16-box[0],16-box[1]),s,255,font=f,stroke_width=round(bold*4),stroke_fill=255); w,h=m.size
 if k:m=m.transform((w+int(k*h)+2,h),Image.Transform.AFFINE,(1,k,-k*h,0,1,0),Image.Resampling.BICUBIC)
 m=m.crop(m.getbbox()); h=m.height;m=m.resize((round(m.width*128/h),128),Image.Resampling.LANCZOS);w=m.width; p=20;a=Image.new('L',(w+2*p,128+2*p));a.paste(m,(p,p));o=a.filter(ImageFilter.MaxFilter(2*round(ol*4)+1)); im=Image.new('RGBA',a.size); im.paste((17,14,15,255),(0,0),o); fill=Image.new('RGBA',a.size);draw=ImageDraw.Draw(fill)
 for y in range(a.height):
  t=max(0,min(1,(y-p)/127)); draw.line((0,y,a.width,y),fill=tuple(round(u*(1-t)+v*t) for u,v in zip(top,bot))+(255,))
 im.paste(fill,(0,0),a);return im.resize((round(im.width/4),42),Image.Resampling.LANCZOS)
args=['ffmpeg','-v','error','-y','-i','source.mp4'];filters=[]
for i,(pieces,y,d) in enumerate(zip(rows,[551,539,493,536,551],cues)):
 parts=[part(*p) for p in pieces];im=Image.new('RGBA',(sum(p.width for p in parts)-6*(len(parts)-1),42));x=0
 for p in parts:im.alpha_composite(p,(x,0));x+=p.width-6
 name=str(D/f'{i}.png');im.save(name);args+=['-i',name];filters.append(f"{'[0:v]' if not i else '[v'+str(i)+']'}[{i+1}:v]overlay=x=(W-w)/2:y={y-21}:enable='between(n,{d['start']},{d['end']})'[v{i+1}]")
filters.append("[v5]subtitles=dialogue.zh.srt:force_style='FontName=Microsoft YaHei,FontSize=11,Alignment=2,MarginV=5,Outline=1,Shadow=0'[out]")
sp.run(args+['-filter_complex',';'.join(filters),'-map','[out]','-map','0:a','-t','10.01','-c:v','libx264','-crf','16','-c:a','copy','-movflags','+faststart','bilingual_styled_hard.mp4'],check=True)