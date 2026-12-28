# Cuts the client's own photos to the site's picture slots. Usage: python -I gen.py <client photos dir> <site dir>
import sys, os
from PIL import Image, ImageOps
src, site = sys.argv[1], sys.argv[2]
out = os.path.join(site, 'assets', 'img', 'work'); os.makedirs(out, exist_ok=True)
# slot: (source photo, width, height, focus x, focus y, zoom)
M = {
 'proj-1': ('IMG_9724', 1600, 1067, .5, .5, 1), 'proj-2': ('IMG_9772', 1600, 1067, .5, .55, 1), 'proj-3': ('IMG_0672', 1600, 1067, .5, .5, 1),
 'proj-4': ('IMG_0407', 1600, 1067, .5, .5, 1), 'proj-5': ('IMG_0316', 1600, 1067, .5, .5, 1), 'proj-6': ('IMG_0465', 1600, 1067, .5, .5, 1),
 'proj-7': ('IMG_0830', 1600, 1067, .5, .5, 1), 'proj-8': ('IMG_9854', 1600, 1067, .5, .5, 1), 'proj-9': ('IMG_0395', 1600, 1067, .5, .5, 1),
 'proj-10': ('IMG_9728', 1600, 1067, .5, .5, 1), 'proj-hero': ('IMG_9729', 1920, 1280, .5, .5, 1),
 'exc-hero': ('IMG_9512', 1920, 1080, .5, .5, 1), 'exc-water': ('IMG_9770', 1280, 800, .5, .5, 1), 'exc-sewer': ('IMG_0620', 1280, 853, .5, .5, 1),
 'exc-float': ('IMG_0653', 1920, 1080, .55, .25, 1.15), 'exc-tile-1': ('IMG_9982', 1200, 1500, .45, .5, 1), 'exc-tile-2': ('IMG_9771', 1200, 1500, .5, .5, 1),
 'exc-tile-3': ('IMG_0673', 1200, 1500, .45, .5, 1), 'exc-cta': ('IMG_8875', 1920, 1080, .5, .45, 1),
 'con-hero': ('IMG_0406', 1920, 1280, .5, .5, 1), 'con-walls': ('IMG_0319', 1280, 853, .5, .5, 1), 'con-driveways': ('IMG_0465', 1280, 853, .5, .6, 1),
 'con-grow': ('IMG_0831', 1920, 1280, .5, .5, 1), 'con-tile-1': ('IMG_0413', 1200, 1500, .6, .5, 1), 'con-tile-2': ('IMG_9987', 1200, 1500, .3, .5, 1),
 'con-tile-3': ('IMG_9850', 1200, 1500, .5, .5, 1),
 'about-hero': ('IMG_0043', 1920, 1280, .5, .5, 1), 'about-overview': ('IMG_9530', 1280, 853, .5, .55, 1), 'about-grow': ('IMG_0297', 1920, 1439, .5, .5, 1),
 'about-split': ('IMG_0615', 1280, 1600, .5, .55, 1), 'about-tile-utilities': ('IMG_9972', 1280, 880, .5, .5, 1), 'about-tile-pads': ('IMG_0671', 1280, 880, .5, .5, 1),
 'about-tile-foundations': ('IMG_0317', 1280, 880, .5, .5, 1), 'about-tile-demolition': ('IMG_9853', 1280, 880, .5, .5, 1),
 'proc-hero': ('IMG_9518', 1920, 1315, .55, .62, 1.45), 'proc-step-3': ('IMG_9971', 1280, 853, .5, .5, 1), 'proc-step-4': ('IMG_0331', 1280, 853, .5, .5, 1),
 'contact-hero': ('IMG_0466', 1920, 992, .5, .55, 1),
 'contact-run-1': ('80806446798', 900, 1200, .5, .5, 1), 'contact-run-2': ('IMG_0451', 900, 1020, .5, .5, 1), 'contact-run-3': ('IMG_9486', 900, 1200, .5, .6, 1),
 'contact-run-4': ('IMG_0649', 900, 1020, .5, .5, 1), 'contact-run-5': ('IMG_0328', 900, 1200, .5, .5, 1), 'contact-run-6': ('IMG_9773', 900, 1020, .5, .6, 1),
 'contact-run-7': ('IMG_0409', 900, 1200, .5, .45, 1), 'contact-run-8': ('IMG_0608', 900, 1020, .5, .5, 1),
 'home-exc-septic': ('IMG_9724', 1600, 1000, .5, .45, 1), 'home-exc-water': ('IMG_9770', 1600, 1067, .5, .45, 1), 'home-exc-sewer': ('IMG_0620', 1600, 1067, .5, .5, 1),
 'home-con-foundations': ('IMG_0401', 1600, 1067, .4, .35, 1.3), 'home-con-walls': ('IMG_0320', 1600, 1067, .5, .5, 1), 'home-con-driveways': ('IMG_0465', 1600, 1067, .5, .55, 1),
 'home-proc-3': ('IMG_0653', 1600, 1067, .55, .25, 1.3), 'home-proc-4': ('IMG_0304', 1600, 1067, .5, .5, 1),
 'home-who-1': ('IMG_0333', 1200, 1500, .45, .5, 1), 'home-who-2': ('IMG_0303', 1200, 1500, .3, .5, 1), 'home-who-3': ('IMG_9852', 1200, 1500, .4, .5, 1),
 'home-float-1': ('IMG_9530', 800, 600, .55, .6, 1.3), 'home-float-2': ('IMG_8874', 700, 700, .5, .5, 1), 'home-float-3': ('IMG_9487', 600, 800, .5, .6, 1),
 'home-float-4': ('IMG_0672', 800, 500, .5, .5, 1), 'home-float-5': ('IMG_0404', 700, 700, .55, .3, 1.5), 'home-float-6': ('IMG_9855', 800, 600, .5, .5, 1),
}
files = os.listdir(src)
for slot, (name, w, h, fx, fy, z) in M.items():
    f = [x for x in files if x.startswith(name + '.') or x.startswith(name + '_')][0]
    im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert('RGB')
    W, H = im.size; a = w / h
    cw, ch = (W, W / a) if W / H <= a else (H * a, H)
    cw, ch = cw / z, ch / z
    x = min(max(fx * W - cw / 2, 0), W - cw); y = min(max(fy * H - ch / 2, 0), H - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch))).resize((w, h), Image.LANCZOS)
    im.save(os.path.join(out, slot + '.jpg'), quality=80, optimize=True, progressive=True)   # saved without EXIF, so no GPS position goes on the site
print(len(M), 'photos written;', sum(os.path.getsize(os.path.join(out, s + '.jpg')) for s in M) // 1024, 'KB')
print(' '.join(M))
