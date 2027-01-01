import json,os
from PIL import Image
S='/home/claude/site/de/';FL='/home/claude/g/node_modules/@lobehub/fluent-emoji-3d/assets/'
T=[('g16','A2','Die Besichtigung','معاينة الشقة','🔑','''Am Montag besichtigt Rami eine Wohnung im vierten Stock. = يوم الاثنين يعاين رامي شقة في الطابق الرابع.
Vor dem Haus warten schon zwanzig andere Leute. = أمام البيت ينتظر عشرون شخصاً آخر.
Es gibt keinen Aufzug, und alle sind müde. = لا يوجد مصعد، والجميع متعبون.
Eine alte Frau trägt zwei schwere Taschen. = امرأة مسنّة تحمل حقيبتين ثقيلتين.
Niemand hilft ihr, nur Rami nimmt die Taschen. = لا أحد يساعدها، رامي وحده يأخذ الحقيبتين.
Oben öffnet die Frau die Tür und lacht. = في الأعلى تفتح المرأة الباب وتضحك.
„Ich bin die Vermieterin“, sagt sie. = تقول: «أنا المؤجّرة».
„Und ich glaube, ich habe meinen Mieter gefunden.“ = «وأظن أنني وجدت مستأجري.»''',[('Wie viele Leute warten vor dem Haus?',['Zwanzig','Vier','Zwei']),('Was macht Rami auf der Treppe?',['Er hilft einer Frau','Er ruft ein Taxi','Er geht nach Hause']),('Wer ist die alte Frau?',['Die Vermieterin','Seine Oma','Eine Mieterin'])]),
('g17','A2','Die falsche Nachricht','الرسالة الخطأ','💬','''Sara will ihrer Freundin eine Nachricht schreiben. = تريد سارة أن تكتب رسالة لصديقتها.
Sie schreibt: „Der Kurs ist so langweilig!“ = تكتب: «الدورة مملة جداً!»
Dann sieht sie den Namen: Sie hat an ihren Lehrer geschrieben. = ثم ترى الاسم: لقد كتبت إلى معلمها.
Ihr Gesicht wird ganz rot. = يحمرّ وجهها كله.
Nach fünf Minuten kommt eine Antwort. = بعد خمس دقائق يأتي جواب.
„Danke für Ihre Ehrlichkeit“, schreibt der Lehrer. = يكتب المعلم: «شكراً على صراحتك».
„Morgen lernen wir auf dem Markt. Bringen Sie Hunger mit!“ = «غداً نتعلم في السوق. أحضري معك الجوع!»
Am nächsten Tag lernt Sara dreißig neue Wörter und isst drei Brezeln. = في اليوم التالي تتعلم سارة ثلاثين كلمة جديدة وتأكل ثلاث كعكات بريتسل.''',[('Wem hat Sara geschrieben?',['Dem Lehrer','Der Freundin','Der Mutter']),('Wie reagiert der Lehrer?',['Freundlich','Wütend','Gar nicht']),('Wo ist der nächste Unterricht?',['Auf dem Markt','Im Kino','Zu Hause'])]),
('g18','B1','Der ehrliche Finder','الأمين الذي وجد المحفظة','👛','''Als Tarek abends aus der U-Bahn stieg, sah er ein Portemonnaie auf dem Boden. = عندما نزل طارق من المترو مساءً، رأى محفظة على الأرض.
Darin waren vierhundert Euro und ein altes Foto. = كان فيها أربعمئة يورو وصورة قديمة.
Obwohl er selbst wenig Geld hatte, suchte er sofort nach einer Adresse. = رغم أن ماله قليل، بحث فوراً عن عنوان.
Er fand nur den Namen einer Bäckerei. = لم يجد إلا اسم مخبز.
Am nächsten Morgen fuhr er eine Stunde durch die ganze Stadt. = في الصباح التالي قطع المدينة كلها في ساعة.
Der Bäcker begann zu weinen, als er das Foto sah. = بدأ الخبّاز يبكي عندما رأى الصورة.
Es war das einzige Bild, das er von seiner Frau hatte. = كانت الصورة الوحيدة التي يملكها لزوجته.
„Das Geld können Sie behalten“, sagte er. = قال: «المال يمكنك أن تحتفظ به».
Tarek lehnte ab, aber seitdem bekommt er jeden Samstag frisches Brot. = رفض طارق، لكنه منذ ذلك الحين يحصل كل سبت على خبز طازج.''',[('Was war für den Bäcker am wichtigsten?',['Das Foto','Das Geld','Die Adresse']),('Wie fand Tarek den Besitzer?',['Durch den Namen einer Bäckerei','Durch die Polizei','Durch das Internet']),('Was bekommt Tarek jetzt jede Woche?',['Brot','Vierhundert Euro','Ein Foto'])]),
('g19','B1','Nachbarn im Dunkeln','جيران في العتمة','🕯️','''An einem Winterabend fiel plötzlich im ganzen Haus der Strom aus. = في مساء شتوي انقطعت الكهرباء فجأة عن المبنى كله.
Zuerst ärgerte sich Nadia, weil sie gerade arbeitete. = انزعجت نادية أولاً لأنها كانت تعمل.
Dann hörte sie Stimmen im Treppenhaus und öffnete die Tür. = ثم سمعت أصواتاً في بيت الدرج ففتحت الباب.
Herr Kaya brachte Kerzen, und Familie Vogt kochte Suppe auf einem Campingkocher. = أحضر السيد كايا شموعاً، وطبخت عائلة فوغت شوربة على موقد تخييم.
Nachbarn, die sich seit Jahren nur grüßten, erzählten einander Geschichten. = جيران لم يتبادلوا منذ سنوات إلا التحية راحوا يروون القصص لبعضهم.
Nach drei Stunden ging das Licht wieder an. = بعد ثلاث ساعات عاد الضوء.
Für einen Moment war es ganz still. = ساد الصمت لحظة.
Dann machte Herr Kaya das Licht wieder aus, und alle lachten. = ثم أطفأ السيد كايا الضوء من جديد، فضحك الجميع.''',[('Warum war Nadia zuerst verärgert?',['Sie konnte nicht weiterarbeiten','Sie hatte Hunger','Die Nachbarn waren laut']),('Was veränderte der Stromausfall?',['Die Nachbarn lernten sich kennen','Nadia zog um','Das Haus wurde verkauft']),('Warum machte Herr Kaya das Licht aus?',['Damit der schöne Abend weitergeht','Um Strom zu sparen','Weil er schlafen wollte'])]),
('g20','B1','Fünfzig Absagen','خمسون رفضاً','📮','''Nachdem Amal nach Leipzig gezogen war, schrieb sie jede Woche fünf Bewerbungen. = بعد أن انتقلت أمل إلى لايبزيغ، كتبت خمس طلبات عمل كل أسبوع.
Meistens bekam sie eine Absage oder gar keine Antwort. = غالباً كان يصلها رفض أو لا جواب أبداً.
Die Absagen hängte sie an die Küchenwand. = كانت تعلّق رسائل الرفض على جدار المطبخ.
„Warum tust du dir das an?“, fragte ihre Mitbewohnerin. = سألتها شريكتها في السكن: «لماذا تفعلين هذا بنفسك؟»
„Damit ich sehe, wie viel Mut ich schon hatte“, antwortete Amal. = أجابت أمل: «كي أرى كم كنت شجاعة حتى الآن».
Bei der fünfzigsten Bewerbung wurde sie endlich eingeladen. = مع الطلب الخمسين دُعيت أخيراً.
Im Gespräch wurde sie nach ihrer größten Stärke gefragt. = في المقابلة سُئلت عن أكبر نقطة قوة عندها.
Amal zeigte einfach ein Foto von ihrer Küchenwand. = أرتهم أمل ببساطة صورة لجدار مطبخها.
Am nächsten Tag hatte sie die Stelle. = في اليوم التالي حصلت على الوظيفة.''',[('Was machte Amal mit den Absagen?',['Sie hängte sie an die Wand','Sie warf sie weg','Sie schickte sie zurück']),('Warum behielt sie die Briefe?',['Als Zeichen ihres Mutes','Für die Polizei','Aus Langeweile']),('Was zeigte sie im Gespräch?',['Ein Foto der Küchenwand','Ihr Zeugnis','Einen Brief der Mitbewohnerin'])]),
('g21','B2','Der Algorithmus und der Apfelkuchen','الخوارزمية وكعكة التفاح','🥧','''Das kleine Café der Familie Brand stand kurz vor dem Aus. = كان مقهى عائلة براند الصغير على وشك الإغلاق.
Ein Berater empfahl ein Programm, das vorhersagen sollte, was die Gäste kaufen würden. = نصح مستشار ببرنامج يتوقع ما سيشتريه الزبائن.
Laut dem Programm lohnte sich der Apfelkuchen der Großmutter nicht mehr. = بحسب البرنامج لم تعد كعكة التفاح الخاصة بالجدة مربحة.
Also wurde er von der Karte gestrichen. = فحُذفت من القائمة.
Was das Programm nicht wissen konnte: Viele Stammgäste kamen gerade wegen des Kuchens. = ما لم يستطع البرنامج معرفته: أن كثيراً من الزبائن الدائمين كانوا يأتون من أجل الكعكة بالذات.
Sie bestellten ihn zwar selten, aber sie mochten es, dass er da war. = كانوا يطلبونها نادراً، لكنهم أحبوا وجودها.
Innerhalb eines Monats sank der Umsatz um ein Drittel. = خلال شهر انخفضت المبيعات بمقدار الثلث.
Die Großmutter band sich wortlos die Schürze um. = ربطت الجدة مريولها دون كلمة.
Seither steht auf der Karte: „Apfelkuchen. Rechnet sich nicht. Schmeckt trotzdem.“ = منذ ذلك الحين مكتوب في القائمة: «كعكة تفاح. غير مربحة. لكنها لذيذة.»''',[('Warum wurde der Kuchen gestrichen?',['Das Programm hielt ihn für unrentabel','Er schmeckte nicht','Die Großmutter war krank']),('Was übersah das Programm?',['Die Bedeutung des Kuchens für die Stammgäste','Den Preis der Äpfel','Die Öffnungszeiten']),('Um wie viel sank der Umsatz?',['Um ein Drittel','Um die Hälfte','Auf ein Drittel'])]),
('g22','B2','Die Übersetzerin','المترجمة','🗣️','''Seit zwanzig Jahren dolmetschte Hala im Krankenhaus zwischen Ärzten und Patienten. = منذ عشرين سنة تترجم هالة في المستشفى بين الأطباء والمرضى.
Eines Tages sollte sie einem alten Mann mitteilen, dass er nicht mehr gesund werde. = ذات يوم كان عليها أن تبلغ رجلاً مسناً أنه لن يشفى.
Der Arzt sprach sachlich und schaute dabei auf seinen Bildschirm. = تكلم الطبيب بجفاف وهو ينظر إلى شاشته.
Hätte sie nur die Wörter übersetzt, wäre alles korrekt gewesen. = لو ترجمت الكلمات فقط لكان كل شيء صحيحاً.
Stattdessen bat sie den Arzt, sich zu setzen und dem Mann in die Augen zu sehen. = بدلاً من ذلك طلبت من الطبيب أن يجلس وينظر في عيني الرجل.
Dann übersetzte sie Satz für Satz, langsam und ohne etwas wegzulassen. = ثم ترجمت جملة جملة، ببطء ودون أن تحذف شيئاً.
Der alte Mann schwieg lange und bedankte sich schließlich bei beiden. = صمت الرجل طويلاً ثم شكرهما كليهما.
„Ich habe heute auch eine Sprache gelernt“, sagte der Arzt auf dem Flur. = قال الطبيب في الممر: «أنا أيضاً تعلمت اليوم لغة».''',[('Was störte Hala an der Situation?',['Der Arzt sah den Patienten nicht an','Der Patient war unhöflich','Sie kannte die Wörter nicht']),('Wie übersetzte sie?',['Langsam und vollständig','Nur das Wichtigste','Sie übersetzte nicht']),('Welche „Sprache“ meint der Arzt?',['Menschlich mit Patienten umzugehen','Arabisch','Die Fachsprache'])]),
('g23','B2','Das Haus am Fluss','البيت على النهر','🏚️','''Jahrelang hatten sich die Brüder Anton und Emil um das Haus ihrer Eltern gestritten. = سنوات طويلة تنازع الأخوان أنطون وإميل على بيت والديهما.
Je länger der Streit dauerte, desto weniger erinnerten sie sich an den Grund. = كلما طال النزاع قلّ تذكّرهما للسبب.
Im Frühjahr wurde das Haus bei einem Hochwasser schwer beschädigt. = في الربيع تضرر البيت بشدة في فيضان.
Ohne voneinander zu wissen, fuhren beide noch in derselben Nacht hin. = دون أن يعرف أحدهما بالآخر، ذهب كلاهما في الليلة نفسها.
Sie schaufelten bis zum Morgen Schlamm, ohne ein Wort zu wechseln. = جرفا الطين حتى الصباح دون أن يتبادلا كلمة.
Im Keller fand Emil schließlich eine Kiste mit ihren alten Schlittschuhen. = في القبو وجد إميل أخيراً صندوقاً فيه مزالجهما القديمة.
„Die linken sind alle deine“, sagte er, und Anton musste lachen. = قال: «كل الفردات اليسرى لك»، فاضطر أنطون إلى الضحك.
Das Haus wurde verkauft, der Streit blieb im Schlamm zurück. = بيع البيت، وبقي الخلاف في الطين.''',[('Was geschah im Frühjahr?',['Das Haus wurde überschwemmt','Die Eltern kamen zurück','Emil verkaufte das Haus']),('Was brachte die Brüder wieder zusammen?',['Die gemeinsame Arbeit und eine Erinnerung','Ein Anwalt','Das Geld']),('Was bedeutet der letzte Satz?',['Der Streit ist vorbei','Der Streit geht weiter','Das Haus ist sauber'])])]
f=S+'data/stories.json';O=[s for s in json.load(open(f)) if s['id'] not in {t[0] for t in T}]
for id,lv,de,ar,em,l,q in T:
    fn=None
    for k in('-'.join('%x'%ord(c) for c in em),'-'.join('%x'%ord(c) for c in em if c!='\ufe0f')):
        for x in('.webp','.png'):
            if os.path.exists(FL+k+x):fn=FL+k+x
    assert fn,em;Image.open(fn).convert('RGBA').resize(Image.open(S+'img/g1.webp').size,Image.LANCZOS).save(S+f'img/{id}.webp',quality=88)
    O.append({'id':id,'lv':lv,'de':de,'ar':ar,'l':[dict(zip(('de','ar'),[y.strip() for y in r.rsplit(' = ',1)])) for r in l.split('\n')],'q':[{'q':a,'o':b} for a,b in q]})
O.sort(key=lambda s:(s['lv'],int(s['id'][1:])));json.dump(O,open(f,'w'),ensure_ascii=False,separators=(',',':'));print(len(O),Image.open(S+'img/g1.webp').size)
