import os
t=open('/home/claude/rcres/template.html').read().replace('MASK',open('/home/claude/rcres/mask.txt').read())
d='/home/claude/feelthebeat-site/site/racketclubsp/resumo';os.makedirs(d,exist_ok=True)
open(d+'/index.html','w').write(t);print('ok',len(t))
