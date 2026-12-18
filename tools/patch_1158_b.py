# 1.1.5.8 патч B (УЖЕ ПРИМЕНЁН, не запускать): версия 1.1.5.8, сборка под приватный репозиторий
import json
P='/home/claude/p/www/index.html';s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    k=s.count(o);assert k==c,(k,c,o[:70]);s=s.replace(o,n)
rep("const VER='1.1.5.7'","const VER='1.1.5.8'")
rep("CHG={'1.1.5.7':[","CHG={'1.1.5.8':[\"После удаления заметки появляется «Вернуть» на несколько секунд\",\"Чаты: поиск по сообщениям (лупа в шапке) и закрепление сообщения (в меню сообщения); в группе закреплять может создатель\",\"ПК: горячие клавиши N, /, Esc, ? ; настройка «Меньше анимаций» (включается сама, если так настроено в телефоне)\",\"Защита: профили нельзя выгрузить списком, монеты и серию нельзя накрутить одним запросом\"],'1.1.5.7':[")
open(P,'w',encoding='utf-8').write(s)
v=json.load(open('/home/claude/p/www/version.json',encoding='utf-8'));v['version']='1.1.5.8'
v['notes'].insert(0,"1.1.5.8: «Вернуть» после удаления заметки, поиск и закрепление в чатах, горячие клавиши на ПК, меньше анимаций, усиленная защита")
json.dump(v,open('/home/claude/p/www/version.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
pk=open('/home/claude/p/package.json',encoding='utf-8').read();assert '"version": "1.1.5.7"' in pk
open('/home/claude/p/package.json','w',encoding='utf-8').write(pk.replace('"version": "1.1.5.7"','"version": "1.1.5.8"'))
# сборка: ключ из секрета, релиз APK в отдельный публичный репозиторий (если настроен)
W='/home/claude/p/.github/workflows/build.yml';w=open(W,encoding='utf-8').read()
def wr(o,n):
    global w
    assert w.count(o)==1,o[:60];w=w.replace(o,n)
wr("jobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n",
   "jobs:\n  build:\n    runs-on: ubuntu-latest\n    env:\n      APK_REPO: ${{ vars.APK_REPO }}\n    steps:\n      - uses: actions/checkout@v4\n      - name: Ключ подписи из секрета KEYSTORE_B64 (если задан; иначе берётся debug.keystore из проекта)\n        env:\n          KS: ${{ secrets.KEYSTORE_B64 }}\n        run: if [ -n \"$KS\" ]; then echo \"$KS\" | base64 -d > debug.keystore && echo \"Ключ подписи взят из секрета\"; fi\n")
wr('run: sed -i "s#__REPO__#${GITHUB_REPOSITORY}#" www/index.html','run: sed -i "s#__REPO__#${APK_REPO:-$GITHUB_REPOSITORY}#" www/index.html')
wr("      - name: Publish release (APK for in-app updates)\n        if: steps.wb.outcome == 'success'\n",
   "      - name: Publish release (APK for in-app updates)\n        if: steps.wb.outcome == 'success' && env.APK_REPO == ''\n")
wr("      - name: Report widget build failure",
   "      - name: Publish release to the public APK repository (when this repository is private)\n        if: steps.wb.outcome == 'success' && env.APK_REPO != ''\n        uses: softprops/action-gh-release@v2\n        with:\n          repository: ${{ vars.APK_REPO }}\n          token: ${{ secrets.APK_REPO_TOKEN }}\n          tag_name: v${{ steps.v.outputs.ver }}\n          name: PastMetki ${{ steps.v.outputs.ver }}\n          body_path: release.md\n          files: pastmetki-${{ steps.v.outputs.ver }}.apk\n          make_latest: true\n      - name: Report widget build failure")
open(W,'w',encoding='utf-8').write(w)
print('ok')
