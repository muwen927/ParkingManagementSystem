# -*- coding: utf-8 -*-
"""生成 Git 提交记录截图（真实 git log 输出渲染为终端风格图片）"""
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

sys.stdout.reconfigure(encoding='utf-8')

PROJ = r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem'
OUT = PROJ + r'\docs\提交材料\Git提交记录截图.png'

CMD_FONT = 'C:/Windows/Fonts/consola.ttf'
CN_FONT = 'C:/Windows/Fonts/msyh.ttc'
f_cmd = ImageFont.truetype(CMD_FONT, 15)
f_out = ImageFont.truetype(CN_FONT, 15)
f_title = ImageFont.truetype(CN_FONT, 14)


def git(*args):
    r = subprocess.run(['git', '-C', PROJ] + list(args),
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return r.stdout.rstrip('\n')


log_lines = git('log', '--graph', '--pretty=format:%h %ad %s', '--date=short').splitlines()
remote_lines = [l for l in git('remote', '-v').splitlines() if l.strip()]
branch = git('rev-parse', '--abbrev-ref', 'HEAD')
total = git('rev-list', '--count', 'HEAD')

content = [
    ('cmd', f'git log --graph --oneline --date=short'),
    ('out', ''),
] + [('out', l) for l in log_lines] + [
    ('out', ''),
    ('cmd', 'git remote -v'),
    ('out', ''),
] + [('out', l) for l in remote_lines] + [
    ('out', ''),
    ('cmd', 'git branch --show-current && git rev-list --count HEAD'),
    ('out', branch),
    ('out', total + ' commits'),
]

LINE_H = 26
PAD_X, PAD_TOP, PAD_BOTTOM = 26, 58, 26
TITLE_H = 36
W = 1240
H = TITLE_H + PAD_TOP + LINE_H * len(content) + PAD_BOTTOM

img = Image.new('RGB', (W, H), (12, 12, 12))
d = ImageDraw.Draw(img)

# 标题栏
d.rectangle((0, 0, W, TITLE_H), fill=(48, 48, 48))
d.text((16, 8), 'Git 提交记录 — ParkingManagementSystem  (main 分支)', font=f_title, fill=(220, 220, 220))

y = TITLE_H + 22
prompt = 'PS C:\\Users\\侯宇建\\Desktop\\Java实训\\ParkingManagementSystem> '
for kind, line in content:
    if kind == 'cmd':
        d.text((PAD_X, y), '$', font=f_cmd, fill=(0, 200, 90))
        d.text((PAD_X + 18, y), line, font=f_cmd, fill=(240, 240, 240))
    else:
        d.text((PAD_X, y), line, font=f_out, fill=(205, 205, 205))
    y += LINE_H

# 底部提示行（含中文路径，须用中文字体）
d.text((PAD_X, y + 4), prompt, font=f_out, fill=(0, 200, 90))
img.save(OUT)
print('已生成:', OUT, f'{W}x{H}, 提交数={total}')
