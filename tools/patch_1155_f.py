P='/home/claude/proj/www/index.html'
s=open(P,encoding='utf-8').read()
a=s.index("plView=()=>{");b=s.index("if(tab==='u'&&!acs)return 4;return null}",a)
s=s[:a]+"plView=()=>{if(!me())return null;\n if(tab==='m')return 0;\n if(tab==='n')return 1;\n if(tab==='c')return 2;\n "+s[b:]
open(P,'w',encoding='utf-8').write(s)
