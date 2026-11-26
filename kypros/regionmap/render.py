#!/usr/bin/env python3
"""Render a region-map tilemap (.bin) with region_map.png tiles + region_map.pal palettes."""
import sys, struct
from PIL import Image
def load_pal(p):
    L=open(p).read().split('\n')[3:]; return [tuple(map(int,l.split())) for l in L if l.strip()]
def render(tiles_png, pal, binf, out, w=30, h=20):
    t=Image.open(tiles_png); tw=t.size[0]//8; px=t.load()
    data=open(binf,'rb').read(); im=Image.new('RGB',(w*8,h*8)); o=im.load()
    for i in range(w*h):
        e=struct.unpack_from('<H',data,i*2)[0]; idx=e&0x3FF; hf=e>>10&1; vf=e>>11&1; pb=e>>12
        tx,ty=(idx%tw)*8,(idx//tw)*8
        for y in range(8):
            for x in range(8):
                sx=7-x if hf else x; sy=7-y if vf else y
                c=px[tx+sx,ty+sy] if ty+sy<t.size[1] else 0
                col=pal[pb*16+c] if pb*16+c<len(pal) else (255,0,255)
                o[(i%w)*8+x,(i//w)*8+y]=col
    im.save(out)
if __name__=='__main__':
    render(sys.argv[1], load_pal(sys.argv[2]), sys.argv[3], sys.argv[4])
