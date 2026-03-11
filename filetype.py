#!/usr/bin/env python3
"""filetype - Detect file type by magic bytes. Zero deps."""
import sys
MAGIC={b'\x89PNG':'PNG image',b'\xff\xd8\xff':'JPEG image',b'GIF8':'GIF image',b'PK':'ZIP archive',b'\x1f\x8b':'Gzip',b'%PDF':'PDF document',b'\x7fELF':'ELF binary',b'#!':'Script',b'{':'JSON',b'[':'JSON array',b'<':'XML/HTML',b'\xfe\xff':'UTF-16 BE',b'\xff\xfe':'UTF-16 LE'}
def detect(path):
    with open(path,'rb') as f:head=f.read(16)
    for magic,ftype in MAGIC.items():
        if head.startswith(magic):return ftype
    try:head.decode('utf-8');return'UTF-8 text'
    except:return'Binary data'
def main():
    for f in sys.argv[1:]:print(f'{detect(f):20s}  {f}')
if __name__=='__main__':main()
