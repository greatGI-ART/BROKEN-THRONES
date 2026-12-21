import re,sys
s=open(sys.argv[1]).read()
js='\n;\n'.join(m.group(1) for m in re.finditer(r'<script(?![^>]*src)(?![^>]*type="text/x)[^>]*>(.*?)</script>',s,re.S))
open('/tmp/all.js','w').write(js)
