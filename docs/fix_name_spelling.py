# -*- coding: utf-8 -*-
"""全局统一姓名用字：朱嘉俊 -> 朱嘉骏"""
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

OLD, NEW = '朱嘉俊', '朱嘉骏'

# 1) 纯文本文件
text_files = [
    r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem\docs\report_text.py',
    r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem\README.md',
    r'C:\Users\侯宇建\Desktop\Java实训\ParkingManagementSystem\sql\parkingdb.sql',
]
for p in text_files:
    raw = open(p, 'rb').read()
    for enc in ('utf-8-sig', 'utf-8', 'gbk'):
        try:
            t = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    if OLD in t:
        open(p, 'wb').write(t.replace(OLD, NEW).encode('utf-8'))
        print('已改文本:', p.split('\\')[-1])
    else:
        print('无“俊”:', p.split('\\')[-1])

# 2) 选题申请表（UTF-16 HTML）
p = r'C:\Users\侯宇建\Desktop\Java实训\03-1 小组选题申请表.doc'
t = open(p, 'rb').read().decode('utf-16')
if OLD in t:
    open(p, 'wb').write(t.replace(OLD, NEW).encode('utf-16'))
    print('已改: 03-1 小组选题申请表.doc')
else:
    print('03-1 中未见“俊”')

# 3) 个人贡献表（docx，含改名后的朱嘉骏那份）
import docx
cand = r'C:\Users\侯宇建\Desktop\Java实训\朱嘉骏《Java程序设计课程设计》个人贡献内容及评分.docx'
d = docx.Document(cand)
changed = 0
for para in d.paragraphs:
    for r in para.runs:
        if OLD in r.text:
            r.text = r.text.replace(OLD, NEW)
            changed += 1
for tb in d.tables:
    for row in tb.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for r in para.runs:
                    if OLD in r.text:
                        r.text = r.text.replace(OLD, NEW)
                        changed += 1
if changed:
    d.save(cand)
print('贡献表改动 run 数:', changed)

# 4) 数据库数据
sql = "UPDATE parkingdb.sys_user SET real_name='朱嘉骏' WHERE username='zhujj'; SELECT username, real_name FROM parkingdb.sys_user;"
r = subprocess.run([r'C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe',
                    '-u', 'root', '-p123456', '--default-character-set=utf8mb4', '-N', '-e', sql],
                   capture_output=True, text=True, encoding='utf-8', errors='replace')
print('DB:', r.stdout.strip().replace('\n', ' | '))

# 5) 复查整个 Java实训 目录还有没有漏网的“朱嘉俊”
import os
left = []
for root, dirs, files in os.walk(r'C:\Users\侯宇建\Desktop\Java实训'):
    dirs[:] = [x for x in dirs if x not in ('out', '.git', 'node_modules')]
    for fn in files:
        path = os.path.join(root, fn)
        low = fn.lower()
        try:
            if low.endswith(('.py', '.md', '.sql', '.bat', '.txt')):
                t = open(path, 'rb').read()
                for enc in ('utf-8-sig', 'utf-8', 'gbk'):
                    try:
                        s = t.decode(enc)
                        break
                    except UnicodeDecodeError:
                        continue
                else:
                    continue
                if OLD in s:
                    left.append(path)
            elif low.endswith('.docx'):
                dd = docx.Document(path)
                s = '\n'.join(p.text for p in dd.paragraphs)
                for tb in dd.tables:
                    for row in tb.rows:
                        for cell in row.cells:
                            s += cell.text
                if OLD in s:
                    left.append(path)
            elif low.endswith('.doc') and not low.startswith('~$'):
                s = open(path, 'rb').read()
                if OLD.encode('utf-16-le') in s or OLD.encode('gbk', errors='ignore') in s:
                    left.append(path)
        except Exception:
            pass
print('仍含“俊”的文件:', left if left else '无')
