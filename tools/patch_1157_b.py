# 1.1.5.7 патч B (УЖЕ ПРИМЕНЁН): версия, список изменений, правила, Android
import re,json
P='/home/claude/p/www/index.html';s=open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:60]);s=s.replace(o,n)
rep("const VER='1.1.5.5'","const VER='1.1.5.7'")
rep("CHG={'1.1.5.5':[","CHG={'1.1.5.7':[\"Безопасность: закрыта дыра в аватарках, защита страницы (CSP), чужие сообщения в чате нельзя подделать или править\",\"Время сообщений берётся с сервера, часовой пояс по умолчанию как на телефоне (можно выбрать вручную в настройках)\",\"Кнопка «Назад» возвращает на предыдущее место: вкладку, чат, день календаря, заметку\",\"Строка «Повтор»: выровнена по правому краю, подпись «Не повторять», значок времени не обрезается\"],'1.1.5.5':[")
open(P,'w',encoding='utf-8').write(s)
# version.json / package.json
v=json.load(open('/home/claude/p/www/version.json',encoding='utf-8'))
v['version']='1.1.5.7';v['notes'].insert(0,"1.1.5.7: безопасность (аватарки, CSP, правила чатов), время сообщений с сервера и пояс как на телефоне, «Назад» помнит предыдущее место, строка повтора по правому краю")
json.dump(v,open('/home/claude/p/www/version.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
pk=open('/home/claude/p/package.json',encoding='utf-8').read();assert '"version": "1.1.5.5"' in pk
open('/home/claude/p/package.json','w',encoding='utf-8').write(pk.replace('"version": "1.1.5.5"','"version": "1.1.5.7"'))
# правила Firestore: сообщения личных чатов
R='/home/claude/p/firestore.rules';r=open(R,encoding='utf-8').read()
old="""      match /msgs/{m} {
        allow read, write: if request.auth != null
          && request.auth.uid in get(/databases/$(database)/documents/chats/$(c)).data.members;
      }"""
assert r.count(old)==1
new="""      // 1.1.5.7: автора сообщения нельзя подделать; чужое сообщение можно менять только в полях k (пункты), dn (выполнено), st (ответ на запрос).
      // Время sts, если есть, обязано быть серверным. Удалять могут оба участника (так работает «очистить историю» после подтверждения).
      match /msgs/{m} {
        allow read: if request.auth != null
          && request.auth.uid in get(/databases/$(database)/documents/chats/$(c)).data.members;
        allow create: if request.auth != null
          && request.auth.uid in get(/databases/$(database)/documents/chats/$(c)).data.members
          && request.resource.data.f == request.auth.uid
          && (!('sts' in request.resource.data) || request.resource.data.sts == request.time);
        allow update: if request.auth != null
          && request.auth.uid in get(/databases/$(database)/documents/chats/$(c)).data.members
          && request.resource.data.f == resource.data.f
          && (resource.data.f == request.auth.uid
              || request.resource.data.diff(resource.data).affectedKeys().hasOnly(['k', 'dn', 'st']));
        allow delete: if request.auth != null
          && request.auth.uid in get(/databases/$(database)/documents/chats/$(c)).data.members;
      }"""
r=r.replace(old,new)
# файлы: не больше 50 читателей
old2="&& request.auth.uid in request.resource.data.m\n"
assert r.count(old2)==1
r=r.replace(old2,old2+"        && request.resource.data.m.size() <= 50\n")
open(R,'w',encoding='utf-8').write(r)
# Android: запретить adb backup
PR='/home/claude/p/native/prep.sh';p=open(PR,encoding='utf-8').read()
add='''# 1.1.7: данные приложения нельзя вытащить через adb backup
sed -i 's/android:allowBackup="true"/android:allowBackup="false"/' android/app/src/main/AndroidManifest.xml
grep -q 'android:allowBackup="false"' android/app/src/main/AndroidManifest.xml || echo "::warning::allowBackup не удалось выключить"
'''.replace('1.1.7','1.1.5.7')
marker="echo \"Версия ${VER}, versionCode ${VC}\"\n"
assert p.count(marker)==1
p=p.replace(marker,marker+add)
open(PR,'w',encoding='utf-8').write(p)
print('ok')
