cd /home/claude/sb; [ "$1" = b ] && (timeout 560 python3 build.py 2>&1| grep -E "blaszak|bad|Err|line|miejsc|podglad|moduly|ploty"); python3 viewmk.py; cd ../t; python3 - <<'Q'
s=open('/home/claude/sb/index.html').read();t=s.replace("const V={","const V={"+open('/tmp/lv.txt').read().strip(),1);assert t!=s;open('idx.html','w').write(t)
Q
sed "s/\['lot','cross','bas','bli'\]/${2}/" cl4.js>cl7b.js; timeout 500 node cl7b.js
