import sys,glob
from PIL import Image
fs=sorted(glob.glob(sys.argv[1])); cols=int(sys.argv[3]) if len(sys.argv)>3 else 5
s=Image.new('RGB',(cols*290,((len(fs)+cols-1)//cols)*362),'white')
for i,f in enumerate(fs): s.paste(Image.open(f).resize((288,360)),((i%cols)*290,(i//cols)*362))
s.save(sys.argv[2]); print(len(fs))
