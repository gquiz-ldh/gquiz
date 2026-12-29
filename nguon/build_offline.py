import re
src = open('math-quiz.html', encoding='utf-8').read()
def lib(path):
    code = open(path, encoding='utf-8').read()
    return code.replace('</script', '<\\/script').replace('<!--', '<\\!--')
libs = {
  'mathjax': 'libs/mj/package/es5/tex-mml-svg.js',
  'xlsx': 'libs/xlsx-0.18.5/package/dist/xlsx.full.min.js',
  'pdf': 'libs/pdfjs-dist-3.11.174/package/build/pdf.min.js',
  'pdfworker': 'libs/pdfjs-dist-3.11.174/package/build/pdf.worker.min.js',
  'three': 'libs/three/package/build/three.min.js',
}
body = src
# offline flag before the MathJax config
marker = '<script>\nwindow.MathJax = {'
assert marker in body
inline = ''.join(f'<script>/* {k} (bundled for offline use) */\n{lib(p)}\n</script>\n' for k, p in libs.items() if k != 'mathjax')
body = body.replace(marker, '<script>window.GQUIZ_OFFLINE = true;</script>\n' + marker, 1)
# MathJax right after its config, then the other libraries, before the app script
cfg_end = body.index('</script>', body.index(marker)) + len('</script>')
body = body[:cfg_end] + f'\n<script>/* MathJax 3.2.2 (bundled) */\n{lib(libs["mathjax"])}\n</script>\n' + inline + body[cfg_end:]
# pdf.js: worker global is already present when inlined
title = re.search(r'<title>(.*?)</title>', body).group(1)
body = body.replace('<title>GQUIZ</title>', '<title>GQUIZ offline</title>', 1)
doc = ('<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
       '<style>html,body{margin:0}</style>\n</head>\n<body>\n' + body + '\n</body>\n</html>\n')
import os; os.makedirs('dist', exist_ok=True)
open('dist/gquiz-offline.html', 'w', encoding='utf-8').write(doc)
print(len(doc.encode('utf-8')) / 1e6, 'MB')
