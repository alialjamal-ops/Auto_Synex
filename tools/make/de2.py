# دروس الألمانية الجديدة: مفردات بحسب الموضوع، بناء الكلمات، محادثة، وفهم مسموع
# كلمة: "de|pl|ar|emoji"  مثال: "de = ar"  سطر محادثة: "A de = ar"  سؤال: (سؤال, [صح, خطأ, خطأ], شرح)
T=[
dict(id='a2-14',lv='A2',de='Wohnung gesucht!',ar='البحث عن شقة',goal='تقرأ إعلان شقة وتسأل عنها بالهاتف',dt='مكالمة عن شقة',
v='''die Anzeige|Anzeigen|إعلان|📰
der Vermieter|Vermieter|مؤجّر|🤵
der Mieter|Mieter|مستأجر|🧑
die Kaution|Kautionen|مبلغ التأمين|💰
die Nebenkosten|Pl.|تكاليف إضافية (ماء وتدفئة)|🧾
der Balkon|Balkone|شرفة|🪴
der Aufzug|Aufzüge|مصعد|🛗
der Keller|Keller|قبو|📦
das Erdgeschoss|Erdgeschosse|الطابق الأرضي|🏠
der Stock||طابق|🏢
möbliert||مفروش|🛋️
besichtigen||يعاين (مكاناً)|👀''',
h='كلمتان تصبحان كلمة',b=[('p','الألمانية تلصق الكلمات معاً: *die Wohnung* + *die Anzeige* = *die Wohnungsanzeige*. المعنى يُقرأ من الآخر: إعلانُ شقةٍ.'),('p','*الأداة دائماً من الكلمة الأخيرة*: *der Keller* + *die Tür* = *die Kellertür*.'),('t',[['القطعتان','الكلمة','المعنى'],['der Müll + der Eimer','der Mülleimer','سلة المهملات'],['das Haus + die Nummer','die Hausnummer','رقم البيت'],['wohnen + das Zimmer','das Wohnzimmer','غرفة الجلوس']])],
e='''Die Wohnung liegt *im dritten Stock*. = تقع الشقة في الطابق الثالث.
Die *Nebenkosten* sind im Preis enthalten. = التكاليف الإضافية مشمولة في السعر.
Kann ich die Wohnung morgen *besichtigen*? = هل أستطيع معاينة الشقة غداً؟
Die *Kaution* beträgt zwei Monatsmieten. = التأمين يساوي إيجار شهرين.''',
d='''A Guten Tag, ich rufe wegen der Wohnungsanzeige an. Ist die Wohnung noch frei? = نهارك سعيد، أتصل بخصوص إعلان الشقة. هل ما زالت متاحة؟
B Ja, sie ist noch frei. Sie hat zwei Zimmer und einen Balkon. = نعم، ما زالت متاحة. فيها غرفتان وشرفة.
A Wie hoch ist die Miete? = كم الإيجار؟
B Sechshundert Euro und hundert Euro Nebenkosten. = ستمئة يورو، ومئة يورو تكاليف إضافية.
A Gibt es einen Aufzug? = هل يوجد مصعد؟
B Leider nicht, aber die Wohnung ist im ersten Stock. = للأسف لا، لكن الشقة في الطابق الأول.
A Kann ich sie am Mittwoch besichtigen? = هل أستطيع معاينتها يوم الأربعاء؟
B Ja, um siebzehn Uhr. Die Adresse schicke ich Ihnen. = نعم، الساعة الخامسة مساءً. سأرسل لك العنوان.''',
q=[('das Haus + die Tür = ___ Haustür',['die','das','der'],'الأداة من الكلمة الأخيرة: die Tür'),('ماذا تعني *der Mietvertrag*؟',['عقد الإيجار','مبلغ الإيجار','المستأجر'],'die Miete + der Vertrag'),('تدفع هذا المبلغ مرة واحدة، ويعود إليك عند المغادرة:',['die Kaution','die Nebenkosten','die Anzeige'],'Kaution = التأمين'),('Die Wohnung ist schon ___: Bett, Tisch und Schrank sind da.',['möbliert','besichtigt','frei'],'فيها أثاث'),('Ich wohne ___ zweiten Stock.',['im','am','auf'],'im + Stock')],
dq=[('كم يدفع المستأجر كل شهر مع التكاليف؟',['700 يورو','600 يورو','100 يورو'],'600 + 100'),('ماذا لا يوجد في البيت؟',['مصعد','شرفة','غرفتان'],'Leider nicht'),('متى موعد المعاينة؟',['الأربعاء الساعة 17','الاثنين الساعة 7','الأربعاء الساعة 15'],'am Mittwoch um siebzehn Uhr')],
n='frei = متاح، فارغ;der Eimer = دلو;enthalten = مشمول;*betragen = يبلغ (رقماً)',
z=['في الإعلانات تقرأ اختصارات: *2 ZKB* تعني غرفتين ومطبخاً وحماماً، و*NK* هي Nebenkosten، و*KT* هي Kaution.','*Warmmiete* هو الإيجار مع التدفئة والتكاليف، و*Kaltmiete* من دونها. اسأل دائماً: أي رقم هو المكتوب؟','لا تدفع أي مبلغ قبل أن ترى الشقة وتوقّع العقد. إعلانات كثيرة جداً للبيع السريع تكون احتيالاً.']),
dict(id='a2-15',lv='A2',de='Wie wird das Wetter?',ar='الطقس والطبيعة',goal='تفهم نشرة الطقس وتخطّط لرحلة',dt='هل نذهب إلى الجبل؟',
v='''die Wolke|Wolken|غيمة|☁️
der Schnee||ثلج|❄️
der Wind|Winde|ريح|💨
das Gewitter|Gewitter|عاصفة رعدية|⛈️
der Nebel||ضباب|🌫️
der Himmel||سماء|🌌
der Grad|Grade|درجة (حرارة)|🌡️
der Baum|Bäume|شجرة|🌳
der Vogel|Vögel|طائر|🐦
trocken||جاف|🏜️
nass||مبلّل|💦
frieren||يبرد، يتجمّد|🥶''',
h='es في الطقس، ونهاية ‎-ig',b=[('p','في الطقس الفاعل دائماً *es*: *Es regnet*، *Es schneit*. لا أحد يقوم بالفعل، لكن الجملة تحتاج فاعلاً.'),('p','أضف *-ig* إلى اسم الطقس فيصير صفة:'),('t',[['الاسم','الصفة','المعنى'],['die Sonne','sonnig','مشمس'],['der Wind','windig','عاصف'],['die Wolke','wolkig','غائم'],['der Nebel','neblig','ضبابي']])],
e='''Morgen *regnet es* im ganzen Land. = غداً تمطر في كل البلاد.
Im Norden ist es *windig* und kalt. = في الشمال الجو عاصف وبارد.
Es sind nur drei *Grad*. = درجة الحرارة ثلاث درجات فقط.
Nach dem *Gewitter* war alles nass. = بعد العاصفة كان كل شيء مبلّلاً.''',
d='''A Hast du den Wetterbericht gehört? = هل سمعت نشرة الطقس؟
B Ja. Am Samstag ist es sonnig, aber am Sonntag kommt ein Gewitter. = نعم. السبت مشمس، لكن الأحد تأتي عاصفة رعدية.
A Dann fahren wir am Samstag in die Berge! = إذن نذهب السبت إلى الجبال!
B Gut, aber oben liegt noch Schnee. = حسناً، لكن ما زال هناك ثلج في الأعلى.
A Wie kalt ist es dort? = كم البرد هناك؟
B Ungefähr zwei Grad. Nimm eine warme Jacke mit. = درجتان تقريباً. خذ معك سترة دافئة.
A Mache ich. Ich will nicht frieren! = سأفعل. لا أريد أن أبرد!''',
q=[('كيف تقول «تمطر»؟',['Es regnet.','Er regnet.','Regen ist.'],'الطقس مع es'),('Der Wind ist stark. Es ist ___.',['windig','winde','der Wind'],'-ig تصنع صفة'),('عكس *nass* هو',['trocken','kalt','windig'],'nass مبلّل، trocken جاف'),('Heute sind es dreißig ___.',['Grad','Wetter','Himmel'],'درجة الحرارة'),('Man sieht nichts. Es ist sehr ___.',['neblig','sonnig','trocken'],'der Nebel ضباب')],
dq=[('متى تأتي العاصفة؟',['يوم الأحد','يوم السبت','اليوم'],'am Sonntag kommt ein Gewitter'),('لماذا يحتاج إلى سترة دافئة؟',['الحرارة في الجبل نحو درجتين','لأنها تمطر','لأنه مريض'],'Ungefähr zwei Grad')],
n='es schneit = تثلج;der Norden = الشمال;*der Wetterbericht = نشرة الطقس;oben = في الأعلى;ungefähr = تقريباً',
z=['الألمان يحبون الحديث عن الطقس مع من لا يعرفونهم. *Schönes Wetter heute, oder?* بداية محادثة ممتازة.','*Mir ist kalt* تعني «أشعر بالبرد». أما *Ich bin kalt* فتعني أنك شخص بارد المشاعر!','نهاية *-ig* تُلفظ في الفصحى مثل *-ich*: *sonnig* زونِش.']),
dict(id='a2-16',lv='A2',de='Mein Handy und ich',ar='الهاتف والإنترنت',goal='تشرح مشكلة تقنية وتطلب المساعدة',dt='كلمة السر لا تعمل',
v='''die Nachrichten|Pl.|الأخبار|📺
das Passwort|Passwörter|كلمة السر|🔑
der Akku|Akkus|بطارية الهاتف|🔋
das Netz|Netze|شبكة|📶
die Datei|Dateien|ملف|📄
der Drucker|Drucker|طابعة|🖨️
das Ladekabel|Ladekabel|كابل الشحن|🔌
der Kopfhörer|Kopfhörer|سماعة الرأس|🎧
herunterladen||ينزّل (ملفاً)|⬇️
sich anmelden||يسجّل الدخول|🔐
löschen||يحذف|🗑️
speichern||يحفظ|💾''',
h='أفعال التقنية المنفصلة',b=[('p','كثير من أفعال الحاسوب منفصلة. البادئة تذهب إلى آخر الجملة: *Ich lade die Datei herunter*.'),('t',[['الفعل','في الجملة','المعنى'],['anmelden','Ich melde mich an.','أسجّل الدخول'],['abmelden','Ich melde mich ab.','أسجّل الخروج'],['ausschalten','Schalte das Handy aus!','أطفئ الهاتف'],['einschalten','Schalte es wieder ein.','شغّله من جديد']]),('p','مع *können* و*müssen* يعود الفعل قطعة واحدة في الآخر: *Du musst dich anmelden*.')],
e='''*Lade* die App einfach *herunter*. = نزّل التطبيق ببساطة.
Ich habe mein *Passwort* vergessen. = نسيت كلمة السر.
Der *Akku* ist fast leer. = البطارية فارغة تقريباً.
*Speichere* die Datei, bevor du gehst. = احفظ الملف قبل أن تذهب.''',
d='''A Kannst du mir helfen? Ich kann mich nicht anmelden. = هل تستطيع مساعدتي؟ لا أستطيع تسجيل الدخول.
B Hast du das richtige Passwort? = هل عندك كلمة السر الصحيحة؟
A Ich glaube schon, aber es funktioniert nicht. = أظن ذلك، لكنها لا تعمل.
B Dann klick auf „Passwort vergessen“. = إذن اضغط على «نسيت كلمة السر».
A Okay, ich habe eine E-Mail bekommen. = حسناً، وصلني بريد إلكتروني.
B Öffne den Link und schreib ein neues Passwort. = افتح الرابط واكتب كلمة سر جديدة.
A Super, es klappt! Oh nein, jetzt ist mein Akku leer. = رائع، نجح الأمر! أوه لا، الآن بطاريتي فارغة.''',
q=[('Ich lade die Datei ___.',['herunter','an','unter'],'herunterladen منفصل'),('Du musst dich zuerst ___.',['anmelden','meldest an','an melden dich'],'بعد müssen يعود الفعل كاملاً'),('الهاتف لا يعمل لأن ___ leer ist.',['der Akku','die Datei','das Netz'],'البطارية فارغة'),('عكس *speichern* هو',['löschen','öffnen','anmelden'],'يحفظ ويحذف'),('Schalte das Handy bitte ___!',['aus','ab','zu'],'ausschalten = يطفئ')],
dq=[('ما مشكلة الفتاة؟',['لا تستطيع تسجيل الدخول','ضاع هاتفها','لا يوجد إنترنت'],'Ich kann mich nicht anmelden'),('كيف حُلّت المشكلة؟',['كتبت كلمة سر جديدة','اشترت هاتفاً جديداً','اتصلت بالشركة'],'schreib ein neues Passwort')],
n='leer = فارغ;öffnen = يفتح;klicken = يضغط;es klappt = ينجح الأمر;*schalten = يشغّل أو يبدّل',
z=['*Das Handy* كلمة ألمانية خالصة رغم شكلها. الإنجليزي لا يفهمها بمعنى الهاتف.','*Es klappt* من أكثر العبارات استعمالاً في الحياة اليومية: نجح الأمر، أو مشى الحال.','الرمز @ اسمه *at*، والنقطة *Punkt*، والشرطة *Bindestrich*. ستحتاجها حين تملي بريدك بالهاتف.']),
dict(id='a2-17',lv='A2',de='Herzlichen Glückwunsch!',ar='الأعياد والمناسبات',goal='تهنّئ وتكتب بطاقة دعوة',dt='عيد ميلاد مفاجئ',
v='''das Fest|Feste|عيد، احتفال|🎉
der Geburtstag|Geburtstage|عيد ميلاد|🎂
die Hochzeit|Hochzeiten|عرس|💒
Weihnachten||عيد الميلاد|🎄
Ostern||عيد الفصح|🐣
die Kerze|Kerzen|شمعة|🕯️
der Glückwunsch|Glückwünsche|تهنئة|💐
das Feuerwerk|Feuerwerke|ألعاب نارية|🎆
die Torte|Torten|قالب حلوى|🍰
das Lied|Lieder|أغنية|🎵
schmücken||يزيّن|🎀
auspacken||يفتح (هدية)|🎁''',
h='zum أم zur مع التهاني',b=[('p','نهنّئ بـ *Alles Gute* أو *Herzlichen Glückwunsch* ثم *zu + Dativ*: *zum* للمذكر والمحايد، و*zur* للمؤنث.'),('t',[['المناسبة','التهنئة'],['der Geburtstag','Alles Gute zum Geburtstag!'],['die Hochzeit','Herzlichen Glückwunsch zur Hochzeit!'],['die Prüfung','Glückwunsch zur Prüfung!'],['Weihnachten','Frohe Weihnachten!']]),('p','في التاريخ نضيف *-ten* حتى 19 و*-sten* من 20: *am vierten Mai*، *am einundzwanzigsten Juni*.')],
e='''Herzlichen Glückwunsch *zur* Hochzeit! = مبارك زواجكما!
Wir feiern *am zehnten* August. = نحتفل في العاشر من آب.
An *Weihnachten* schmücken wir den Baum. = في عيد الميلاد نزيّن الشجرة.
Die Kinder *packen* die Geschenke *aus*. = يفتح الأطفال الهدايا.''',
d='''A Weißt du, dass Paul am Freitag Geburtstag hat? = هل تعرف أن عيد ميلاد باول يوم الجمعة؟
B Echt? Wie alt wird er? = حقاً؟ كم سيصبح عمره؟
A Dreißig! Ich möchte eine Überraschungsparty machen. = ثلاثين! أريد أن أقيم حفلة مفاجئة.
B Tolle Idee! Ich backe eine Torte. = فكرة رائعة! سأخبز قالب حلوى.
A Und ich kaufe Kerzen und schmücke die Wohnung. = وأنا أشتري الشموع وأزيّن الشقة.
B Um wie viel Uhr kommt er nach Hause? = في أي ساعة يعود إلى البيت؟
A Um sieben. Wir müssen um halb sieben da sein. = الساعة السابعة. يجب أن نكون هناك الساعة السادسة والنصف.
B Dann singen wir zusammen ein Lied! = ثم نغني معاً أغنية!''',
q=[('Alles Gute ___ Geburtstag!',['zum','zur','zu'],'der Geburtstag → zum'),('Glückwunsch ___ Hochzeit!',['zur','zum','am'],'die Hochzeit → zur'),('نقول في 24 كانون الأول:',['Frohe Weihnachten!','Frohe Ostern!','Gute Besserung!'],'Weihnachten عيد الميلاد'),('Wir feiern am ___ Mai. (4)',['vierten','vier','viersten'],'حتى 19 نضيف -ten'),('Auf der Torte sind dreißig ___.',['Kerzen','Lieder','Feste'],'die Kerze شمعة')],
dq=[('كم سيصبح عمر باول؟',['30','13','40'],'Dreißig'),('متى يجب أن يكونا في الشقة؟',['الساعة 6:30','الساعة 7:30','الساعة 7:00'],'um halb sieben = 6:30')],
n='backen = يخبز;toll = رائع;echt = حقاً;frohe = سعيدة (في التهاني)',
z=['لا تهنّئ ألمانياً بعيد ميلاده قبل اليوم نفسه. كثيرون يعتبرون ذلك فألاً سيئاً.','من عيد ميلاده هو من يدعو عادة ويدفع الطعام أو يجلب الحلوى إلى العمل.','*halb sieben* هي السادسة والنصف، لا السابعة والنصف. هذا أشهر سبب لضياع المواعيد.']),
dict(id='a2-18',lv='A2',de='Wir kochen zusammen',ar='الطبخ والمطعم',goal='تتبع وصفة بالألمانية وتشرحها',dt='في المطبخ',
v='''die Zwiebel|Zwiebeln|بصل|🧅
der Knoblauch||ثوم|🧄
das Öl|Öle|زيت|🫒
das Salz||ملح|🧂
das Mehl||طحين|🌾
die Pfanne|Pfannen|مقلاة|🍳
der Topf|Töpfe|طنجرة|🍲
das Messer|Messer|سكين|🔪
die Gabel|Gabeln|شوكة|🍴
der Löffel|Löffel|ملعقة|🥄
braten||يقلي|🥘
rühren||يحرّك|🥣''',
h='خطوات الوصفة',b=[('p','الوصفة تُكتب غالباً بالمصدر في آخر الجملة: *Zwiebeln schneiden*، *Wasser kochen*. وفي الكلام نستعمل الأمر: *Schneide die Zwiebeln!*'),('p','رتّب الخطوات بهذه الكلمات، والفعل بعدها مباشرة:'),('t',[['الكلمة','المعنى','مثال'],['zuerst','أولاً','Zuerst schneide ich …'],['dann','ثم','Dann brate ich …'],['danach','بعد ذلك','Danach koche ich …'],['zum Schluss','في النهاية','Zum Schluss kommt Salz dazu.']])],
e='''*Zuerst* schneide ich die Zwiebeln klein. = أولاً أقطّع البصل قطعاً صغيرة.
*Dann* brate ich sie in der Pfanne. = ثم أقليها في المقلاة.
*Zum Schluss* kommt ein Löffel Öl dazu. = في النهاية نضيف ملعقة زيت.
*Rühr* die Suppe bitte um! = حرّك الشوربة من فضلك!''',
d='''A Was kochen wir heute? = ماذا نطبخ اليوم؟
B Nudeln mit Tomaten und Knoblauch. Das geht schnell. = معكرونة بالبندورة والثوم. هذا سريع.
A Was soll ich machen? = ماذا أفعل؟
B Schneide bitte zwei Zwiebeln. Das Messer liegt neben dem Topf. = قطّع بصلتين من فضلك. السكين بجانب الطنجرة.
A Fertig! Und jetzt? = انتهيت! والآن؟
B Jetzt brate sie fünf Minuten mit etwas Öl. = الآن اقلِها خمس دقائق مع قليل من الزيت.
A Das riecht gut! Fehlt noch Salz? = رائحته طيبة! هل ينقص ملح؟
B Ja, aber nicht zu viel. Letztes Mal war es sehr salzig! = نعم، لكن ليس كثيراً. المرة الماضية كان مالحاً جداً!''',
q=[('بمَ تقطّع البصل؟',['mit dem Messer','mit dem Löffel','mit der Pfanne'],'das Messer سكين'),('___ schneide ich die Tomaten, dann koche ich die Suppe.',['Zuerst','Zum Schluss','Danach'],'zuerst أولاً'),('Dann ___ die Zwiebeln.',['brate ich','ich brate','braten ich'],'الفعل بعد dann مباشرة'),('Die Suppe isst man mit dem ___.',['Löffel','Messer','Topf'],'ملعقة'),('في الوصفة المكتوبة نقرأ:',['Wasser kochen','Wasser du kochst','Kochen Wasser'],'المصدر في الآخر')],
dq=[('كم دقيقة يُقلى البصل؟',['خمس دقائق','خمس عشرة دقيقة','دقيقتين'],'fünf Minuten'),('لماذا قال: ليس كثيراً من الملح؟',['المرة الماضية كان الطعام مالحاً جداً','لا يوجد ملح','لا يحب الملح'],'Letztes Mal war es sehr salzig')],
n='die Nudeln = معكرونة;fertig = جاهز، انتهى;riechen = تفوح رائحته;dazu = إليه، معه;etwas = قليل من',
z=['قبل الأكل نقول *Guten Appetit!*، ومع الشراب *Prost!* وانظر في عين من أمامك.','*EL* في الوصفات هي Esslöffel (ملعقة كبيرة)، و*TL* هي Teelöffel (ملعقة صغيرة).','*lecker* للطعام فقط. لا تستعملها لوصف شخص.']),
dict(id='a2-19',lv='A2',de='In der Schule',ar='المدرسة والدورات',goal='تتحدث عن دراستك وتسأل عن دورة',dt='التسجيل في دورة',
v='''das Fach|Fächer|مادة دراسية|📚
die Note|Noten|علامة|💯
das Zeugnis|Zeugnisse|شهادة مدرسية|📜
der Unterricht||درس، حصة|🧑‍🏫
die Pause|Pausen|استراحة|☕
die Hausaufgabe|Hausaufgaben|واجب منزلي|📝
der Schüler|Schüler|تلميذ|🎒
die Regel|Regeln|قاعدة|📏
die Anmeldung|Anmeldungen|تسجيل|🖊️
üben||يتدرّب|🏋️
wiederholen||يعيد، يراجع|🔁
schwer||صعب، ثقيل|🪨''',
h='كم؟ ومنذ متى؟',b=[('p','*Seit wann?* تسأل عن البداية، وجوابها *seit + Dativ* مع الحاضر. *Wie lange?* تسأل عن المدة.'),('t',[['السؤال','الجواب'],['Seit wann lernst du Deutsch?','Seit einem Jahr.'],['Wie lange dauert der Kurs?','Drei Monate.'],['Wie oft ist Unterricht?','Zweimal pro Woche.'],['Wie viele Schüler gibt es?','Zwölf.']]),('p','*gut in + Dativ* لما تجيده: *Ich bin gut in Mathe*.')],
e='''*Seit wann* lernst du Deutsch? = منذ متى تتعلم الألمانية؟
Der Kurs *dauert* drei Monate. = تستمر الدورة ثلاثة أشهر.
Wir haben *zweimal pro Woche* Unterricht. = عندنا درس مرتين في الأسبوع.
Ich muss die Regel noch einmal *wiederholen*. = يجب أن أراجع القاعدة مرة أخرى.''',
d='''A Guten Tag, ich möchte einen Deutschkurs machen. = نهارك سعيد، أريد أن ألتحق بدورة ألمانية.
B Gern. Seit wann lernen Sie Deutsch? = بكل سرور. منذ متى تتعلمين الألمانية؟
A Seit sechs Monaten, allein mit einer App. = منذ ستة أشهر، وحدي مع تطبيق.
B Dann machen wir zuerst einen kleinen Test. = إذن نجري أولاً اختباراً صغيراً.
A Wie oft ist der Unterricht? = كم مرة الدرس؟
B Montags und mittwochs, von achtzehn bis zwanzig Uhr. = كل اثنين وأربعاء، من السادسة إلى الثامنة مساءً.
A Gibt es viele Hausaufgaben? = هل الواجبات كثيرة؟
B Ein bisschen. Aber wer übt, lernt schneller! = قليلاً. لكن من يتدرّب يتعلم أسرع!''',
q=[('___ lernst du Deutsch? Seit einem Jahr.',['Seit wann','Wie oft','Wie viel'],'seit → Seit wann'),('Wie oft? ___ pro Woche.',['Dreimal','Drei','Dritte'],'-mal للتكرار'),('تحصل عليها في آخر السنة، وفيها كل العلامات:',['das Zeugnis','die Pause','das Fach'],'شهادة مدرسية'),('عكس *schwer* هو',['leicht','lang','schnell'],'سهل أو خفيف'),('Ich lerne ___ sechs Monaten Deutsch.',['seit','vor','in'],'ما زال مستمراً → seit')],
dq=[('كيف تعلمت الألمانية حتى الآن؟',['وحدها بتطبيق','في المدرسة','مع صديق'],'allein mit einer App'),('متى الدرس؟',['الاثنين والأربعاء مساءً','كل يوم صباحاً','السبت فقط'],'Montags und mittwochs'),('ماذا يحدث أولاً؟',['اختبار صغير','واجب منزلي','استراحة'],'zuerst einen kleinen Test')],
n='der Kurs = دورة;dauern = يستمر;leicht = سهل، خفيف;allein = وحده;ein bisschen = قليلاً',
z=['في ألمانيا علامة *1* هي الأفضل و*6* هي الأسوأ. لا تحزن إن حصلت على 1!','*montags* بحرف صغير وحرف s تعني: كل يوم اثنين.','*Volkshochschule* (VHS) مراكز حكومية رخيصة في كل مدينة، وفيها دورات لغة جيدة.']),
# ---------------- B1
dict(id='b1-12',lv='B1',de='Das Vorstellungsgespräch',ar='مقابلة العمل',goal='تجيب في مقابلة عمل بثقة',dt='المقابلة',
v='''das Vorstellungsgespräch|Vorstellungsgespräche|مقابلة عمل|🤝
die Stärke|Stärken|نقطة قوة|💪
die Schwäche|Schwächen|نقطة ضعف|🩹
die Kenntnis|Kenntnisse|معرفة، إلمام|🧠
der Arbeitgeber|Arbeitgeber|صاحب العمل|🏢
die Überstunde|Überstunden|ساعة إضافية|⏰
die Probezeit|Probezeiten|فترة التجربة|⏳
das Team|Teams|فريق|👥
belastbar||يتحمّل الضغط|🏔️
selbstständig||مستقل، يعمل وحده|🧗
sich vorbereiten||يستعد|📋
verdienen||يكسب، يستحق|💶''',
h='أسماء تأخذ حرف جر ثابتاً',b=[('p','كما للأفعال حروف جر ثابتة، للأسماء أيضاً. احفظ الاسم مع حرفه:'),('t',[['التعبير','الحالة','المعنى'],['Interesse an','Dativ','اهتمام بـ'],['Erfahrung mit','Dativ','خبرة في'],['Kenntnisse in','Dativ','معرفة بـ'],['Lust auf','Akkusativ','رغبة في'],['Verantwortung für','Akkusativ','مسؤولية عن']]),('p','في المقابلة اربط كل قوة بمثال: *Ich bin belastbar. Zum Beispiel habe ich …*')],
e='''Ich habe viel *Erfahrung mit* Kunden. = عندي خبرة كبيرة مع الزبائن.
Woher kommt Ihr *Interesse an* dieser Stelle? = من أين يأتي اهتمامك بهذه الوظيفة؟
Ich habe gute *Kenntnisse in* Excel. = عندي معرفة جيدة ببرنامج إكسل.
Ich kann *selbstständig* und im Team arbeiten. = أستطيع العمل وحدي ومع فريق.''',
d='''A Erzählen Sie mir etwas über sich. = حدّثني قليلاً عن نفسك.
B Ich habe drei Jahre in einem Hotel gearbeitet und viel Erfahrung mit Gästen. = عملت ثلاث سنوات في فندق وعندي خبرة كبيرة مع الضيوف.
A Warum möchten Sie den Arbeitgeber wechseln? = لماذا تريد تغيير صاحب العمل؟
B Ich suche eine neue Herausforderung und möchte mehr Verantwortung übernehmen. = أبحث عن تحدٍّ جديد وأريد أن أتحمّل مسؤولية أكبر.
A Was ist Ihre größte Schwäche? = ما أكبر نقطة ضعف عندك؟
B Ich bin manchmal ungeduldig. Deshalb plane ich meine Arbeit jetzt genauer. = أحياناً أكون قليل الصبر. لذلك أخطّط عملي الآن بدقة أكبر.
A Die Probezeit dauert sechs Monate. Haben Sie noch Fragen? = فترة التجربة ستة أشهر. هل عندك أسئلة أخرى؟
B Ja. Wie groß ist das Team, und gibt es oft Überstunden? = نعم. كم حجم الفريق؟ وهل الساعات الإضافية كثيرة؟''',
q=[('Ich habe Interesse ___ dieser Stelle.',['an','für','auf'],'Interesse an + Dativ'),('Sie hat viel Erfahrung ___ Kindern.',['mit','an','für'],'Erfahrung mit'),('Ich trage die Verantwortung ___ das Projekt.',['für','an','mit'],'Verantwortung für + Akk'),('من يعمل جيداً تحت الضغط هو',['belastbar','selbstständig','ungeduldig'],'يتحمّل الضغط'),('أفضل جواب عن نقطة الضعف:',['ضعف حقيقي صغير وكيف تعالجه','لا توجد عندي نقاط ضعف','قائمة بكل عيوبك'],'الصدق مع خطوة عملية')],
dq=[('أين عمل المتقدم سابقاً؟',['في فندق','في مطعم','في بنك'],'in einem Hotel'),('كيف يعالج قلة صبره؟',['يخطّط عمله بدقة','يعمل وحده','يأخذ إجازة'],'plane ich meine Arbeit genauer'),('كم مدة فترة التجربة؟',['6 أشهر','3 أشهر','سنة'],'sechs Monate')],
n='wechseln = يبدّل;übernehmen = يتولّى;ungeduldig = قليل الصبر;genau = دقيق;zum Beispiel = مثلاً',
z=['سؤال الراتب جوابه بالسنة والإجمالي: *Ich stelle mir 38.000 Euro brutto im Jahr vor*.','اجلب معك سؤالين على الأقل. «لا أسئلة عندي» تُفهم أحياناً على أنها قلة اهتمام.','بعد يوم أرسل بريداً قصيراً: *Vielen Dank für das freundliche Gespräch*.']),
dict(id='b1-13',lv='B1',de='Umwelt und Müll',ar='البيئة والنفايات',goal='تناقش حماية البيئة وتعطي اقتراحات',dt='أي سلة؟',
v='''der Umweltschutz||حماية البيئة|🌍
die Verschmutzung|Verschmutzungen|تلوّث|🏭
das Plastik||بلاستيك|🧴
die Mülltonne|Mülltonnen|حاوية النفايات|🗑️
das Pfand||رهن الزجاجات|🍾
der Verbrauch||استهلاك|📊
retten||ينقذ|🛟
die Windkraft||طاقة الرياح|🌬️
umweltfreundlich||صديق للبيئة|🌱
sortieren||يفرز (النفايات)|♻️
verschwenden||يبدّد|🚿
schützen||يحمي|🛡️''',
h='‎-bar و un-',b=[('p','أضف *-bar* إلى جذر الفعل فيصير المعنى «يمكن أن يُفعل»: *essen* ثم *essbar* صالح للأكل.'),('t',[['الفعل','الصفة','المعنى'],['trinken','trinkbar','صالح للشرب'],['recyceln','recycelbar','قابل للتدوير'],['machen','machbar','ممكن التنفيذ'],['bezahlen','bezahlbar','سعره معقول']]),('p','و*un-* تعكس الصفة: *bezahlbar* ثم *unbezahlbar*، و*freundlich* ثم *unfreundlich*.')],
e='''Dieses Wasser ist nicht *trinkbar*. = هذا الماء غير صالح للشرب.
Papier und Plastik muss man *trennen*. = يجب فرز الورق عن البلاستيك.
Wir *verschwenden* zu viel Energie. = نحن نبدّد طاقة كثيرة.
Die meisten Flaschen sind *recycelbar*. = معظم الزجاجات قابلة للتدوير.''',
d='''A Warte! Die Flasche gehört nicht in den Müll. = انتظر! الزجاجة لا تُرمى في النفايات.
B Nicht? Wohin denn? = لا؟ إلى أين إذن؟
A Da ist Pfand drauf. Du bringst sie zurück und bekommst fünfundzwanzig Cent. = عليها رهن. تعيدها وتحصل على خمسة وعشرين سنتاً.
B Praktisch! Und wohin kommt das Papier? = عملي! والورق أين يذهب؟
A In die blaue Tonne. Plastik kommt in die gelbe. = في الحاوية الزرقاء. والبلاستيك في الصفراء.
B Das ist aber kompliziert. = هذا معقّد فعلاً.
A Am Anfang ja. Aber so schützen wir die Umwelt. = في البداية نعم. لكن هكذا نحمي البيئة.
B Stimmt. In meiner Stadt verschwenden wir noch zu viel. = صحيح. في مدينتي ما زلنا نبدّد الكثير.''',
q=[('Diese Pilze sind giftig, sie sind nicht ___.',['essbar','gegessen','essend'],'essen + bar'),('Die Miete ist zu hoch, sie ist ___.',['unbezahlbar','bezahlbar','bezahlt'],'un- تعكس المعنى'),('ماذا تعني *lesbar*؟',['يمكن قراءته','قارئ','قراءة'],'-bar = يمكن أن يُفعل'),('Wer das Licht nicht ausmacht, ___ Strom.',['verschwendet','schützt','trennt'],'يبدّد'),('ضع الورق والبلاستيك كلاً على حدة:',['trennen','verbrauchen','retten'],'يفرز')],
dq=[('على ماذا يحصل من يعيد الزجاجة؟',['25 سنتاً','زجاجة جديدة','لا شيء'],'fünfundzwanzig Cent'),('إلى أين يذهب البلاستيك؟',['الحاوية الصفراء','الحاوية الزرقاء','سلة الورق'],'in die gelbe')],
n='trennen = يفصل;giftig = سام;kompliziert = معقّد;praktisch = عملي;stimmt = صحيح;*der Pilz = فطر',
z=['ألوان الحاويات تختلف قليلاً بين المدن. اقرأ الملصق على الحاوية أو صفحة بلديتك.','*Pfand* يُعاد في آلة داخل السوبرماركت، فتطبع لك ورقة تدفع بها عند الصندوق.','الهدوء يوم الأحد قانون في أماكن كثيرة: لا ترمِ الزجاج في الحاويات لأن صوته يزعج الجيران.']),
dict(id='b1-14',lv='B1',de='Ärger mit den Nachbarn',ar='الجيران وحل الخلاف',goal='تشتكي بأدب وتقترح حلاً',dt='الموسيقى العالية',
v='''der Lärm||ضجيج|📢
die Ruhe||هدوء|🤫
die Hausordnung|Hausordnungen|نظام المبنى|📋
das Treppenhaus|Treppenhäuser|بيت الدرج|🪜
die Rücksicht||مراعاة الآخرين|🫶
der Konflikt|Konflikte|خلاف|⚡
das Verständnis||تفهّم|💞
die Entschuldigung|Entschuldigungen|اعتذار|🙇
stören||يزعج|😖
klingeln||يقرع الجرس|🔔
sich streiten||يتشاجر|😠
sich einigen||يتفق|🤝''',
h='كيف تنتقد بلطف',b=[('p','الشكوى المباشرة تُشعل الخلاف. ابدأ بالأدب ثم قل المشكلة ثم اقترح حلاً:'),('t',[['الخطوة','الجملة'],['افتح','Entschuldigen Sie die Störung, aber …'],['صف','Die Musik ist abends leider sehr laut.'],['اطلب','Könnten Sie sie bitte etwas leiser machen?'],['اقترح','Wie wäre es, wenn …?']]),('p','*Es wäre nett, wenn …* و*Ich wäre Ihnen dankbar, wenn …* تجعلان أي طلب مهذباً. الفعل في آخر الجملة.')],
e='''*Könnten Sie* die Musik bitte leiser machen? = هل يمكنكم خفض الموسيقى من فضلكم؟
*Es wäre nett, wenn* Sie nach zehn Uhr leise wären. = سيكون لطيفاً لو هدأتم بعد العاشرة.
*Wie wäre es, wenn* wir uns morgen treffen? = ما رأيكم لو نلتقي غداً؟
Wir haben *uns* schnell *geeinigt*. = اتفقنا بسرعة.''',
d='''A Guten Abend. Entschuldigen Sie die Störung. Ich wohne unter Ihnen. = مساء الخير. أعتذر عن الإزعاج. أسكن تحتكم.
B Oh, hallo! Ist etwas passiert? = أوه، مرحباً! هل حدث شيء؟
A Die Musik ist leider sehr laut, und mein Kind kann nicht schlafen. = الموسيقى للأسف عالية جداً، وطفلي لا يستطيع النوم.
B Das tut mir leid! Das wusste ich nicht. Ich mache sie sofort leiser. = أنا آسف! لم أكن أعرف. سأخفضها فوراً.
A Vielen Dank für Ihr Verständnis. = شكراً جزيلاً على تفهّمك.
B Am Samstag feiere ich Geburtstag. Ist das in Ordnung? = السبت أحتفل بعيد ميلادي. هل هذا مناسب؟
A Natürlich, wenn es ab Mitternacht ruhiger wird. = طبعاً، إذا أصبح الجو أهدأ بعد منتصف الليل.
B Abgemacht! Kommen Sie doch auch vorbei. = اتفقنا! تعالي أنتِ أيضاً.''',
q=[('أي جملة أكثر أدباً؟',['Könnten Sie bitte leiser sein?','Seien Sie leise!','Sie sind zu laut!'],'Könnten Sie + bitte'),('Es wäre nett, wenn Sie das Fahrrad nicht ins Treppenhaus ___.',['stellen würden','würden stellen','stellen Sie'],'الفعل في آخر الجملة الفرعية'),('Nach dem Gespräch haben sie sich ___.',['geeinigt','gestritten','gestört'],'توصّلا إلى اتفاق'),('من يفكر في راحة الآخرين يأخذ',['Rücksicht','Lärm','Streit'],'Rücksicht nehmen'),('أين تقرأ ساعات الهدوء في المبنى؟',['in der Hausordnung','in der Anzeige','im Zeugnis'],'نظام المبنى')],
dq=[('لماذا جاءت الجارة؟',['طفلها لا يستطيع النوم','تريد سكراً','انكسر الباب'],'mein Kind kann nicht schlafen'),('على ماذا اتفقا يوم السبت؟',['هدوء بعد منتصف الليل','لا حفلة','حفلة عند الجارة'],'ab Mitternacht ruhiger')],
n='die Störung = إزعاج;leise = بصوت منخفض;sofort = فوراً;abgemacht = اتفقنا;vorbeikommen = يمرّ للزيارة',
z=['ساعات الهدوء *Ruhezeit* تكون عادة من العاشرة مساءً إلى السادسة أو السابعة صباحاً، ويوم الأحد كله.','قبل أي حفلة علّق ورقة في المدخل: *Am Samstag feiere ich. Bitte entschuldigen Sie, wenn es lauter wird*.','*doch* في الدعوة تجعلها ودودة: *Kommen Sie doch vorbei!*']),
dict(id='b1-15',lv='B1',de='Gesund leben',ar='الصحة ونمط الحياة',goal='تعطي نصيحة وتتحدث عن عاداتك',dt='نصيحة صديقة',
v='''die Ernährung||تغذية|🥗
die Bewegung|Bewegungen|حركة|🏃
der Schlaf||نوم|😴
das Medikament|Medikamente|دواء|💊
die Erkältung|Erkältungen|زكام|🤧
der Husten||سعال|😷
der Muskel|Muskeln|عضلة|🦾
die Gewohnheit|Gewohnheiten|عادة|🔄
das Gewicht|Gewichte|وزن|🏋️
atmen||يتنفّس|🌬️
rauchen||يدخّن|🚬
sich entspannen||يسترخي|🧘''',
h='النصيحة: sollte و würde',b=[('p','ثلاث طرق للنصيحة، من الأخف إلى الأقوى:'),('t',[['الجملة','المعنى'],['Du könntest …','يمكنك أن …'],['An deiner Stelle würde ich …','لو كنت مكانك …'],['Du solltest …','ينبغي أن …'],['Du musst unbedingt …','يجب حتماً أن …']]),('p','بعدها كلها يأتي المصدر في آخر الجملة: *Du solltest mehr schlafen*.')],
e='''Du *solltest* weniger Kaffee trinken. = ينبغي أن تشرب قهوة أقل.
*An deiner Stelle würde ich* zum Arzt gehen. = لو كنت مكانك لذهبت إلى الطبيب.
Regelmäßige *Bewegung* ist gut gegen Stress. = الحركة المنتظمة جيدة ضد التوتر.
Abends *entspanne* ich *mich* mit einem Buch. = مساءً أسترخي مع كتاب.''',
d='''A Du siehst müde aus. Schläfst du schlecht? = تبدو متعباً. هل نومك سيئ؟
B Ja, seit zwei Wochen. Ich arbeite oft bis spät am Computer. = نعم، منذ أسبوعين. أعمل كثيراً حتى وقت متأخر على الحاسوب.
A An deiner Stelle würde ich das Handy abends ausmachen. = لو كنت مكانك لأطفأت الهاتف مساءً.
B Das sagt meine Frau auch. Aber die Gewohnheit ist stark. = زوجتي تقول ذلك أيضاً. لكن العادة قوية.
A Du könntest nach dem Essen eine halbe Stunde spazieren gehen. = يمكنك أن تتمشى نصف ساعة بعد الطعام.
B Gute Idee. Bewegung hilft bestimmt. = فكرة جيدة. الحركة ستساعد بالتأكيد.
A Und wenn es nicht besser wird, solltest du mit einem Arzt sprechen. = وإن لم يتحسن الأمر، ينبغي أن تتحدث مع طبيب.''',
q=[('An deiner Stelle ___ ich mehr Wasser trinken.',['würde','bin','habe'],'würde + المصدر'),('Du solltest nicht so viel ___.',['rauchen','rauchst','geraucht'],'بعد sollte يأتي المصدر'),('أي نصيحة هي الأخف؟',['Du könntest Sport machen.','Du musst Sport machen!','Mach Sport!'],'könntest اقتراح'),('Er hat Husten und Fieber. Er hat eine ___.',['Erkältung','Gewohnheit','Bewegung'],'زكام'),('كل يوم أفعل الشيء نفسه دون تفكير. هذه',['eine Gewohnheit','eine Ernährung','ein Muskel'],'عادة')],
dq=[('ما سبب التعب؟',['يعمل حتى وقت متأخر على الحاسوب','يشرب قهوة كثيرة','يمارس الرياضة ليلاً'],'bis spät am Computer'),('ماذا اقترحت الصديقة بعد الطعام؟',['المشي نصف ساعة','النوم فوراً','شرب الشاي'],'eine halbe Stunde spazieren gehen')],
n='aussehen = يبدو;spazieren gehen = يتمشى;regelmäßig = منتظم;der Stress = توتر;unbedingt = حتماً',
z=['*Hausarzt* هو طبيبك الأول لكل شيء. الاختصاصي يحتاج غالباً إحالة اسمها *Überweisung*.','الأدوية تُباع في *Apotheke* فقط. أما *Drogerie* فللشامبو والمنظفات.','للحالات الطارئة في ألمانيا 112، ولطبيب خارج الدوام 116117.']),
dict(id='b1-16',lv='B1',de='Online einkaufen',ar='الشراء والإرجاع',goal='تعيد منتجاً وتكتب شكوى',dt='الطرد الخطأ',
v='''die Lieferung|Lieferungen|توصيل، شحنة|🚚
der Händler|Händler|تاجر|🏪
das Angebot|Angebote|عرض|🏷️
der Rabatt|Rabatte|خصم|💸
die Rückgabe|Rückgaben|إرجاع|↩️
die Bewertung|Bewertungen|تقييم|⭐
der Schaden|Schäden|ضرر|💥
die Ware|Waren|بضاعة|📦
beschädigt||متضرر|💔
kostenlos||مجاني|🆓
umtauschen||يبدّل (بضاعة)|🔄
zurückschicken||يعيد بالبريد|📮''',
h='wegen و trotz مع Genitiv',b=[('p','*wegen* (بسبب) و*trotz* (رغم) يأتي بعدهما *Genitiv*. المذكر والمحايد: *des … -s*، والمؤنث والجمع: *der*.'),('t',[['الجملة','المعنى'],['wegen des Schadens','بسبب الضرر'],['wegen der Lieferung','بسبب الشحنة'],['trotz des Rabatts','رغم الخصم'],['trotz der Garantie','رغم الكفالة']]),('p','في الكلام اليومي تسمع *wegen dem Schaden* بالـ Dativ. في الكتابة الرسمية استعمل Genitiv.')],
e='''Ich schreibe Ihnen *wegen der* falschen *Lieferung*. = أكتب إليكم بسبب الشحنة الخاطئة.
*Trotz des Rabatts* ist es mir zu teuer. = رغم الخصم هو غالٍ عليّ.
Kann ich die Jacke *umtauschen*? = هل أستطيع تبديل السترة؟
Die *Rückgabe* ist innerhalb von 14 Tagen *kostenlos*. = الإرجاع مجاني خلال 14 يوماً.''',
d='''A Kundenservice, guten Tag. Wie kann ich Ihnen helfen? = خدمة الزبائن، نهارك سعيد. كيف أساعدك؟
B Ich habe Schuhe bestellt, aber eine Lampe bekommen! = طلبت حذاءً، فوصلني مصباح!
A Das tut mir leid. Haben Sie die Bestellnummer? = أعتذر. هل معك رقم الطلب؟
B Ja, vier, sieben, neun, zwei. Außerdem ist die Ware beschädigt. = نعم، أربعة، سبعة، تسعة، اثنان. وفوق ذلك البضاعة متضررة.
A Schicken Sie das Paket bitte zurück. Die Rückgabe ist kostenlos. = أعد الطرد من فضلك. الإرجاع مجاني.
B Und wann bekomme ich die Schuhe? = ومتى أستلم الحذاء؟
A In drei Tagen. Wegen des Fehlers geben wir Ihnen zehn Prozent Rabatt. = بعد ثلاثة أيام. وبسبب الخطأ نعطيك خصم عشرة بالمئة.
B Das ist nett, vielen Dank. = هذا لطيف، شكراً جزيلاً.''',
q=[('Wegen ___ Schadens schicke ich die Ware zurück.',['des','dem','der'],'der Schaden → des Schadens'),('Trotz ___ Garantie zahlt der Händler nicht.',['der','des','die'],'die Garantie → Genitiv: der'),('لا تدفع شيئاً. الخدمة',['kostenlos','beschädigt','teuer'],'مجاني'),('Die Hose ist zu klein. Ich möchte sie ___.',['umtauschen','bewerten','verschwenden'],'يبدّل'),('سعر 50 بدل 60. هذا',['ein Rabatt','eine Lieferung','ein Schaden'],'خصم')],
dq=[('ماذا وصل بدل الحذاء؟',['مصباح','سترة','كتاب'],'eine Lampe bekommen'),('ماذا يقدّم المتجر بسبب الخطأ؟',['خصم 10%','مصباحاً هدية','لا شيء'],'zehn Prozent Rabatt'),('ما رقم الطلب؟',['4792','4729','7492'],'vier, sieben, neun, zwei')],
n='der Schuh = حذاء;der Kundenservice = خدمة الزبائن;innerhalb = خلال;das Prozent = بالمئة',
z=['عند الشراء عبر الإنترنت في الاتحاد الأوروبي لك عادة *14 يوماً* لإرجاع معظم المنتجات بلا سبب. اسمه *Widerrufsrecht*.','*Umtausch* تبديل بشيء آخر، و*Rückgabe* إرجاع المال. في المحل لا يكون الإرجاع دائماً حقاً، فاسأل قبل الشراء.','ابدأ الشكوى المكتوبة بـ *Sehr geehrte Damen und Herren* وأرفق صورة ورقم الطلب.']),
dict(id='b1-17',lv='B1',de='Was gibt es Neues?',ar='الأخبار والإعلام',goal='تلخّص خبراً وتذكر مصدره',dt='هل الخبر صحيح؟',
v='''die Schlagzeile|Schlagzeilen|عنوان خبر|🗞️
der Artikel|Artikel|مقال|📄
die Sendung|Sendungen|برنامج (تلفزيوني)|📺
der Zuschauer|Zuschauer|مشاهد|🍿
die Wahl|Wahlen|انتخاب، اختيار|🗳️
die Politik||سياسة|🏛️
der Bürger|Bürger|مواطن|🧑‍🤝‍🧑
die Wahrheit|Wahrheiten|حقيقة|💎
die Werbepause|Werbepausen|فاصل إعلاني|⏸️
aktuell||حديث، راهن|🆕
informieren||يُعلِم، يخبر|ℹ️
teilen||يشارك|📤''',
h='كيف تذكر المصدر',b=[('p','لا تقل «سمعت» فقط. اذكر من أين جاءت المعلومة:'),('t',[['الأداة','مثال'],['laut + Dativ','Laut der Zeitung …'],['nach + Dativ','Nach Angaben der Polizei …'],['Es heißt, dass …','يقال إن …'],['In dem Artikel steht, dass …','مكتوب في المقال أن …']]),('p','بعد *laut …* يأتي الفعل مباشرة: *Laut der Zeitung steigen die Preise*.')],
e='''*Laut der* Zeitung wird es ein heißer Sommer. = بحسب الجريدة سيكون الصيف حاراً.
*In dem Artikel steht, dass* die Mieten sinken. = مكتوب في المقال أن الإيجارات تنخفض.
*Es heißt, dass* die Schule morgen geschlossen ist. = يقال إن المدرسة مغلقة غداً.
Ich *informiere mich* jeden Morgen über die Nachrichten. = أطّلع كل صباح على الأخبار.''',
d='''A Hast du die Schlagzeile gesehen? „Ab morgen kein Bargeld mehr!“ = هل رأيت العنوان؟ «من الغد لا نقود ورقية!»
B Das glaube ich nicht. Wo steht das? = لا أصدّق ذلك. أين هو مكتوب؟
A Mein Cousin hat es in einer Gruppe geteilt. = ابن عمي شاركه في مجموعة.
B Und was ist die Quelle? = وما المصدر؟
A Hm, keine Ahnung. Da steht nichts. = همم، لا أعرف. لا شيء مكتوب.
B Siehst du? Laut der Zentralbank bleibt das Bargeld. Ich habe es gerade geprüft. = أرأيت؟ بحسب البنك المركزي تبقى النقود. تحقّقت للتو.
A Dann lösche ich die Nachricht lieber. = إذن من الأفضل أن أحذف الرسالة.
B Gut so. Erst prüfen, dann teilen! = أحسنت. تحقّق أولاً ثم شارك!''',
q=[('___ der Polizei gab es keine Verletzten.',['Laut','Weil','Dass'],'laut + Dativ'),('Laut dem Bericht ___ die Preise.',['steigen','die steigen','zu steigen'],'الفعل في الموضع الثاني'),('In dem Artikel ___, dass das Museum schließt.',['steht','stehen','liegt'],'es steht = مكتوب'),('العنوان الكبير فوق الخبر هو',['die Schlagzeile','die Werbepause','die Sendung'],'عنوان الخبر'),('ماذا تفعل قبل مشاركة خبر غريب؟',['أبحث عن المصدر','أشاركه بسرعة','أضيف علامات تعجب'],'Erst prüfen, dann teilen')],
dq=[('من أين جاء الخبر؟',['من ابن العم في مجموعة','من البنك المركزي','من التلفزيون'],'Mein Cousin hat es geteilt'),('ماذا قال البنك المركزي؟',['النقود الورقية باقية','النقود ستُلغى','لم يقل شيئاً'],'bleibt das Bargeld')],
n='das Bargeld = نقود ورقية ومعدنية;keine Ahnung = لا فكرة عندي;prüfen = يفحص، يتحقّق;gerade = الآن، للتو;lieber = يفضّل',
z=['*Tagesschau* نشرة أخبار مدتها ربع ساعة، ولغتها واضحة. وهناك *Nachrichtenleicht* بلغة سهلة للمتعلمين.','*die Nachricht* رسالة أو خبر واحد، و*die Nachrichten* بالجمع هي نشرة الأخبار.','*angeblich* تعني «كما يُزعم» وتوصل شكّك بكلمة واحدة.']),
# ---------------- B2
dict(id='b2-11',lv='B2',de='Die Arbeitswelt im Wandel',ar='سوق العمل يتغيّر',goal='تناقش أثر التقنية على الوظائف',dt='نقاش في الاستراحة',
v='''der Wandel||تحوّل|🔄
der Fachkräftemangel||نقص الكفاءات|🧑‍🔧
die Arbeitslosigkeit||بطالة|📉
die Weiterbildung|Weiterbildungen|تطوير مهني|🎓
die Belastung|Belastungen|عبء، ضغط|🏋️
die Flexibilität||مرونة|🤸
der Selbstständige|Selbstständige|عامل مستقل|🧑‍💻
die Gewerkschaft|Gewerkschaften|نقابة|✊
das Einkommen|Einkommen|دخل|💶
anspruchsvoll||متطلّب، يحتاج جهداً|🧗
einstellen||يوظّف|🤝
sich anpassen||يتكيّف|🦎''',
h='نهايات تصنع الأسماء',b=[('p','من النهاية تعرف الأداة والمعنى. كل هذه النهايات *مؤنثة*:'),('t',[['النهاية','من','الكلمة'],['-keit','flexibel, möglich','die Möglichkeit'],['-heit','sicher, frei','die Freiheit'],['-schaft','Freund, Gewerk','die Freundschaft'],['-ität','flexibel, real','die Flexibilität'],['-ung','belasten, bilden','die Belastung']]),('p','أما *-tum* فمحايدة غالباً: *das Wachstum*، *das Eigentum*. و*-ismus* مذكرة: *der Tourismus*.')],
e='''Viele Betriebe leiden unter dem *Fachkräftemangel*. = تعاني شركات كثيرة من نقص الكفاءات.
Wer sich nicht *anpasst*, verliert den Anschluss. = من لا يتكيّف يتخلّف عن الركب.
Die Firma hat fünfzig neue Leute *eingestellt*. = وظّفت الشركة خمسين شخصاً جديداً.
Ständige *Weiterbildung* wird immer wichtiger. = التطوير المهني المستمر يصبح أهم فأهم.''',
d='''A Glaubst du, dass Roboter uns bald die Arbeit wegnehmen? = هل تظن أن الروبوتات ستأخذ أعمالنا قريباً؟
B Manche Aufgaben sicher. Aber gleichzeitig entstehen neue Berufe. = بعض المهام بالتأكيد. لكن في الوقت نفسه تنشأ مهن جديدة.
A Das hilft einem Fahrer mit fünfzig Jahren wenig. = هذا لا يفيد كثيراً سائقاً في الخمسين.
B Genau deshalb braucht er eine Weiterbildung, und zwar bezahlt vom Betrieb. = لهذا بالضبط يحتاج تدريباً، وعلى حساب الشركة.
A Viele kleine Firmen können sich das kaum leisten. = شركات صغيرة كثيرة بالكاد تستطيع تحمّل ذلك.
B Mag sein. Andererseits klagen alle über den Fachkräftemangel. = ربما. لكن من جهة أخرى يشتكي الجميع من نقص الكفاءات.
A Da hast du recht. Ohne Anpassung geht es auf beiden Seiten nicht. = معك حق. بلا تكيّف من الطرفين لن ينجح الأمر.''',
q=[('___ Flexibilität',['die','der','das'],'-ität مؤنثة دائماً'),('___ Wachstum',['das','die','der'],'-tum محايدة غالباً'),('من *möglich* نصنع',['die Möglichkeit','die Möglichheit','die Möglichschaft'],'بعد -lich تأتي -keit'),('Die Firma sucht Leute. Sie will zehn Personen ___.',['einstellen','anpassen','belasten'],'يوظّف'),('Die Stelle ist schwierig, aber interessant. Sie ist',['anspruchsvoll','arbeitslos','kostenlos'],'تحتاج جهداً')],
dq=[('ما رأي الرجل في الروبوتات؟',['تأخذ مهام وتخلق مهناً جديدة','ستأخذ كل الأعمال','لا تأثير لها'],'gleichzeitig entstehen neue Berufe'),('ما مشكلة الشركات الصغيرة؟',['لا تستطيع دفع تكلفة التدريب','عندها موظفون كثر','لا تحب التقنية'],'können sich das kaum leisten')],
n='entstehen = ينشأ;kaum = بالكاد;gleichzeitig = في الوقت نفسه;klagen über = يشتكي من;andererseits = من جهة أخرى',
z=['*Azubi* متدرّب في نظام التعليم المزدوج: يومان في المدرسة وثلاثة في الشركة، مع راتب.','*Und zwar* تضيف تفصيلاً مهماً: *Ich komme, und zwar schon morgen*.','*Mag sein* تقبل جزءاً من رأي الآخر قبل أن ترد. استعملها في الامتحان الشفهي.']),
dict(id='b2-12',lv='B2',de='Zahlen und Grafiken',ar='البحث ووصف الرسوم البيانية',goal='تصف رسماً بيانياً كما في الامتحان',dt='عرض النتائج',
v='''die Studie|Studien|دراسة (بحثية)|🔬
das Ergebnis|Ergebnisse|نتيجة|🏁
die Grafik|Grafiken|رسم بياني|📊
der Anteil|Anteile|نسبة، حصة|🍕
der Durchschnitt|Durchschnitte|متوسط|➗
die Hälfte|Hälften|نصف|🌓
das Drittel|Drittel|ثلث|🥧
die Mehrheit|Mehrheiten|أغلبية|👥
der Unterschied|Unterschiede|فرق|⚖️
durchführen||يُجري (دراسة)|🧪
betragen||يبلغ (رقماً)|🔢
auffallen||يلفت النظر|👁️''',
h='um أم auf؟',b=[('p','*um* للفرق، و*auf* للنتيجة النهائية: *Der Preis ist um 2 Euro auf 12 Euro gestiegen*، أي زاد 2 ووصل إلى 12.'),('t',[['الخطوة','الجملة الجاهزة'],['افتتح','Die Grafik zeigt, wie viele …'],['اذكر الأهم','Auffällig ist, dass …'],['قارن','Im Vergleich zu 2010 …'],['فسّر','Das könnte daran liegen, dass …'],['اختم','Insgesamt lässt sich sagen, dass …']])],
e='''Der Anteil ist *um* fünf Prozent gestiegen. = ارتفعت النسبة بمقدار خمسة بالمئة.
Die Zahl ist *auf* zwei Millionen gesunken. = انخفض العدد إلى مليونين.
*Auffällig ist, dass* junge Leute weniger fernsehen. = اللافت أن الشباب يشاهدون التلفاز أقل.
Mehr als *die Hälfte* der Befragten war zufrieden. = أكثر من نصف المشاركين كان راضياً.''',
d='''A Die Grafik zeigt, wie Menschen sich über Nachrichten informieren. = يبيّن الرسم كيف يطّلع الناس على الأخبار.
B Was fällt Ihnen besonders auf? = ما الذي يلفت نظرك خصوصاً؟
A Der Anteil der Zeitungsleser ist von sechzig auf dreißig Prozent gesunken. = انخفضت نسبة قراء الصحف من ستين إلى ثلاثين بالمئة.
B Also um die Hälfte. Und woran könnte das liegen? = أي إلى النصف. وما السبب المحتمل؟
A Das könnte daran liegen, dass fast alle ein Smartphone haben. = قد يكون السبب أن الجميع تقريباً يملك هاتفاً ذكياً.
B Gibt es Unterschiede zwischen den Generationen? = هل توجد فروق بين الأجيال؟
A Ja. Im Durchschnitt lesen Ältere dreimal so oft Zeitung. = نعم. في المتوسط يقرأ الأكبر سناً الصحف ثلاثة أضعاف.
B Vielen Dank für die klare Darstellung. = شكراً على العرض الواضح.''',
q=[('Der Preis stieg von 10 auf 12 Euro, also ___ 2 Euro.',['um','auf','von'],'um للفرق'),('Die Zahl sank ___ 500. (النتيجة)',['auf','um','zu'],'auf للنتيجة'),('50 Prozent sind',['die Hälfte','ein Drittel','die Mehrheit'],'النصف'),('Im ___ schlafen Deutsche sieben Stunden.',['Durchschnitt','Unterschied','Anteil'],'في المتوسط'),('لتفسير السبب بحذر تقول:',['Das könnte daran liegen, dass …','Das ist so.','Auffällig ist, dass …'],'könnte تعبّر عن احتمال')],
dq=[('إلى كم وصلت نسبة قراء الصحف؟',['30%','60%','50%'],'von sechzig auf dreißig'),('ما التفسير المقترح؟',['انتشار الهواتف الذكية','ارتفاع سعر الصحف','قلة الأخبار'],'fast alle ein Smartphone haben')],
n='sinken = ينخفض;der Vergleich = مقارنة;insgesamt = إجمالاً;zufrieden = راضٍ;*der Befragte = المشارك في الاستطلاع',
z=['الفاصلة في الأرقام الألمانية عشرية: *3,5 Prozent* هي ثلاثة ونصف، والنقطة للآلاف: *1.000*.','*Prozent* بعد رقم لا تُجمع أبداً: *zehn Prozent*.','لا تذكر كل رقم في الرسم. ثلاثة أرقام ومقارنة واحدة وتفسير واحد تكفي.']),
dict(id='b2-13',lv='B2',de='Ankommen in Deutschland',ar='الهجرة والاندماج',goal='تتحدث عن تجربة الانتقال إلى بلد جديد',dt='عشر سنوات بعد الوصول',
v='''die Heimat||وطن|🏡
die Herkunft||أصل، منشأ|🧭
die Vielfalt||تنوّع|🌈
die Anerkennung|Anerkennungen|اعتراف، معادلة|📜
das Vorurteil|Vorurteile|حكم مسبق|🏷️
die Staatsangehörigkeit|Staatsangehörigkeiten|جنسية|🛂
das Heimweh||حنين إلى الوطن|💔
die Sitte|Sitten|عادة، تقليد|🎎
der Zusammenhalt||تماسك|🧩
fremd||غريب|👽
auswandern||يهاجر (من بلده)|✈️
überwinden||يتغلّب على|🏔️''',
h='بادئات تغيّر الاتجاه',b=[('p','فعل واحد وبادئات مختلفة تعطي اتجاهات مختلفة. *ein-* إلى الداخل، و*aus-* إلى الخارج، و*zu-* نحو، و*ab-* بعيداً.'),('t',[['الفعل','إلى الداخل','إلى الخارج'],['wandern','einwandern','auswandern'],['reisen','einreisen','ausreisen'],['ziehen','einziehen','ausziehen'],['steigen','einsteigen','aussteigen']]),('p','*überwinden* و*überzeugen* لا تنفصلان، لأن النبرة على الجذر: über*win*den.')],
e='''Meine Eltern sind 2015 aus Syrien *ausgewandert*. = هاجر والداي من سوريا عام 2015.
Anfangs hatte ich großes *Heimweh*. = في البداية كان حنيني إلى الوطن كبيراً.
Die *Anerkennung* meines Diploms hat ein Jahr gedauert. = استغرقت معادلة شهادتي سنة.
Sprache hilft, *Vorurteile* zu *überwinden*. = اللغة تساعد في التغلب على الأحكام المسبقة.''',
d='''A Du lebst jetzt seit zehn Jahren hier. Was war am Anfang am schwersten? = تعيش هنا منذ عشر سنوات. ما أصعب شيء في البداية؟
B Die Sprache, und dass mein Abschluss nicht sofort anerkannt wurde. = اللغة، وأن شهادتي لم تُعادَل فوراً.
A Wie hast du das überwunden? = كيف تغلّبت على ذلك؟
B Ich habe vormittags gelernt und abends in einer Küche gearbeitet. = كنت أدرس قبل الظهر وأعمل مساءً في مطبخ.
A Hattest du auch mit Vorurteilen zu kämpfen? = هل واجهت أيضاً أحكاماً مسبقة؟
B Manchmal. Aber im Fußballverein wurde ich sofort aufgenommen. = أحياناً. لكن في نادي كرة القدم استُقبلت فوراً.
A Und wo ist heute deine Heimat? = وأين وطنك اليوم؟
B Ich habe zwei. Das sehe ich als Reichtum, nicht als Problem. = لي وطنان. وأرى ذلك غنى لا مشكلة.''',
q=[('من يترك بلده إلى بلد آخر',['wandert aus','wandert ein','steigt ein'],'aus- إلى الخارج'),('Der Zug ist da. Schnell ___!',['einsteigen','aussteigen','ausziehen'],'الصعود إلى القطار'),('Wir haben alle Probleme ___.',['überwunden','übergewunden','überwinden'],'غير منفصل: بلا ge-'),('أشتاق إلى أهلي وبيتي. عندي',['Heimweh','Zusammenhalt','Vielfalt'],'حنين إلى الوطن'),('رأي عن شخص قبل أن تعرفه:',['ein Vorurteil','eine Sitte','eine Herkunft'],'حكم مسبق')],
dq=[('ماذا فعل مساءً في البداية؟',['عمل في مطبخ','درس اللغة','لعب كرة القدم'],'abends in einer Küche'),('أين وجد ترحيباً سريعاً؟',['في نادي كرة القدم','في الجامعة','في العمل'],'im Fußballverein')],
n='der Abschluss = شهادة التخرج;der Verein = نادٍ، جمعية;aufnehmen = يستقبل;kämpfen = يكافح;der Reichtum = غنى',
z=['*Verein* مفتاح الاندماج في ألمانيا: رياضة وموسيقى وحدائق. التسجيل رخيص والتعارف سريع.','لمعادلة الشهادات الأجنبية ابدأ بالموقع الرسمي *anerkennung-in-deutschland.de*.','*die Heimat* لا جمع شائعاً لها، ولهذا جملة «لي وطنان» في الحوار مؤثرة.']),
dict(id='b2-14',lv='B2',de='Stress, lass nach!',ar='الضغط النفسي والتوازن',goal='تصف الضغط وتناقش الحلول',dt='على حافة الإرهاق',
v='''der Druck||ضغط|🗜️
die Erschöpfung||إرهاق|🪫
das Gleichgewicht||توازن|⚖️
die Aufmerksamkeit||انتباه|🎯
das Selbstvertrauen||ثقة بالنفس|🦁
die Ursache|Ursachen|سبب|🌱
die Wirkung|Wirkungen|تأثير|💫
der Umgang||تعامل|🤲
überfordert||مثقل فوق طاقته|🤯
ausgeglichen||متوازن النفس|🧘
abschalten||يفصل ذهنه|📴
bewältigen||يتغلّب على (مهمة)|🧗''',
h='منفصل أم متصل؟ النبرة تقرر',b=[('p','*um, über, unter, durch* تأتي بالشكلين. إذا كانت النبرة على البادئة فالفعل منفصل ومعناه حسّي، وإذا كانت على الجذر فهو متصل ومعناه مجازي غالباً.'),('t',[['منفصل','متصل'],['umfahren: يصدم ويوقع','umfahren: يدور حول'],['übersetzen: يعبر الماء','übersetzen: يترجم'],['durchschauen: ينظر من خلال','durchschauen: يكشف الحيلة'],['unterhalten: يضع تحت','sich unterhalten: يتحادث']]),('p','في الماضي: المنفصل *um-ge-fahren*، والمتصل *umfahren* بلا ge.')],
e='''Ich habe den Text ins Arabische *übersetzt*. = ترجمت النص إلى العربية.
Am Wochenende kann ich endlich *abschalten*. = في عطلة الأسبوع أستطيع أخيراً أن أفصل ذهني.
Sie fühlt sich von den vielen Aufgaben *überfordert*. = تشعر أنها مثقلة بكثرة المهام.
Gemeinsam haben wir die Krise *bewältigt*. = تجاوزنا الأزمة معاً.''',
d='''A Du wirkst in letzter Zeit ziemlich erschöpft. = تبدو في الفترة الأخيرة مرهقاً جداً.
B Der Druck im Projekt ist enorm. Ich kann abends nicht mehr abschalten. = الضغط في المشروع هائل. لم أعد أستطيع أن أفصل ذهني مساءً.
A Hast du mit deiner Chefin darüber gesprochen? = هل تحدثت مع مديرتك عن ذلك؟
B Noch nicht. Ich möchte nicht schwach wirken. = ليس بعد. لا أريد أن أبدو ضعيفاً.
A Das ist keine Schwäche. Je früher du etwas sagst, desto leichter lässt sich eine Lösung finden. = هذا ليس ضعفاً. كلما تكلمت أبكر، سهل إيجاد حل.
B Vielleicht könnten wir die Aufgaben anders verteilen. = ربما نستطيع توزيع المهام بشكل مختلف.
A Genau. Und nimm dir feste Pausen, sonst verlierst du das Gleichgewicht. = تماماً. وخذ استراحات ثابتة، وإلا فقدت توازنك.
B Du hast recht. Ich vereinbare morgen ein Gespräch. = معك حق. سأحدد غداً موعداً للحديث.''',
q=[('Er hat das Buch aus dem Deutschen ___.',['übersetzt','übergesetzt','übersetzen'],'يترجم: متصل بلا ge'),('سبب ونتيجة:',['Ursache und Wirkung','Druck und Umgang','Aufgabe und Pause'],'سبب وتأثير'),('Zu viele Aufgaben! Ich bin völlig ___.',['überfordert','ausgeglichen','flexibel'],'مثقل فوق طاقته'),('Im Urlaub möchte ich ___ und nicht an die Arbeit denken.',['abschalten','bewältigen','verteilen'],'يفصل ذهنه'),('أي فعل متصل؟',['bewältigen','abschalten','einsteigen'],'be- لا تنفصل أبداً')],
dq=[('لماذا لم يكلّم مديرته؟',['لا يريد أن يبدو ضعيفاً','هي في إجازة','لا يعرفها'],'Ich möchte nicht schwach wirken'),('ما الحل الذي يفكر فيه؟',['توزيع المهام من جديد','ترك العمل','العمل ليلاً'],'die Aufgaben anders verteilen')],
n='wirken = يبدو، يؤثر;ziemlich = إلى حد ما، جداً;verteilen = يوزّع;vereinbaren = يتفق على موعد;sonst = وإلا',
z=['*Feierabend* لحظة انتهاء العمل، وهي محترمة جداً. رسائل العمل بعدها غير مرغوبة في شركات كثيرة.','*Work-Life-Balance* تُستعمل بالإنجليزية، والبديل الألماني *Vereinbarkeit von Beruf und Familie*.','إذا استمر الإرهاق أسابيع فتحدث مع طبيب الأسرة. طلب المساعدة أمر عادي هناك كما هنا.']),
dict(id='b2-15',lv='B2',de='Kunst und Kultur',ar='الفن والثقافة والنقد',goal='تكتب رأيك في فيلم أو كتاب أو معرض',dt='بعد الفيلم',
v='''das Gemälde|Gemälde|لوحة فنية|🖼️
die Ausstellung|Ausstellungen|معرض|🏛️
der Regisseur|Regisseure|مخرج|🎬
die Handlung|Handlungen|حبكة، أحداث|📖
der Schauspieler|Schauspieler|ممثل|🎭
das Publikum||جمهور|👏
die Neugier||فضول|🐈
der Roman|Romane|رواية|📕
beeindruckend||مؤثر، مدهش|🤩
spannend||مشوّق|😱
enttäuscht||خائب الأمل|😞
verkörpern||يجسّد (دوراً)|🦸''',
h='صفات مع حرف جر',b=[('p','صفات كثيرة تحتاج حرف جر ثابتاً. احفظها أزواجاً:'),('t',[['الصفة','المعنى'],['begeistert von + Dat','متحمّس لـ'],['enttäuscht von + Dat','خائب الأمل من'],['bekannt für + Akk','مشهور بـ'],['typisch für + Akk','نموذجي لـ'],['interessiert an + Dat','مهتم بـ'],['neidisch auf + Akk','يحسد']]),('p','بنية المراجعة: ما العمل؟ عمّ يتحدث؟ ما الذي أعجبك؟ ما الذي لم يعجبك؟ لمن تنصح به؟')],
e='''Ich bin *begeistert von* der Ausstellung. = أنا متحمس جداً للمعرض.
Die Stadt ist *bekannt für* ihre Museen. = المدينة مشهورة بمتاحفها.
*Der Film handelt von* einer Familie im Krieg. = يتحدث الفيلم عن عائلة في الحرب.
Die Hauptrolle wird großartig *verkörpert*. = الدور الرئيسي مجسَّد بروعة.''',
d='''A Und, wie fandest du den Film? = إذن، كيف وجدتِ الفيلم؟
B Die Schauspieler waren beeindruckend, aber von der Handlung war ich enttäuscht. = الممثلون كانوا مدهشين، لكن الحبكة خيّبت أملي.
A Wirklich? Ich fand ihn bis zur letzten Minute spannend. = حقاً؟ وجدته مشوقاً حتى الدقيقة الأخيرة.
B Das Ende war doch völlig vorhersehbar! = لكن النهاية كانت متوقعة تماماً!
A Mag sein, aber die Bilder! Der Regisseur ist ja bekannt für seine Landschaften. = ربما، لكن المشاهد! المخرج مشهور بمناظره الطبيعية.
B Da stimme ich dir zu. Jede Szene sah aus wie ein Gemälde. = هنا أوافقك. كل مشهد بدا كلوحة.
A Würdest du ihn weiterempfehlen? = هل تنصحين به؟
B Ja, aber nur auf einer großen Leinwand. = نعم، لكن على شاشة كبيرة فقط.''',
q=[('Ich bin begeistert ___ diesem Roman.',['von','für','an'],'begeistert von + Dativ'),('Wien ist bekannt ___ seine Musik.',['für','von','auf'],'bekannt für + Akk'),('Der Roman handelt ___ einer Reise.',['von','über','an'],'handeln von'),('أحداث الفيلم هي',['die Handlung','das Publikum','das Gemälde'],'الحبكة'),('Ich hatte mehr erwartet. Ich bin',['enttäuscht','begeistert','spannend'],'خائب الأمل')],
dq=[('ما الذي لم يعجب المرأة؟',['الحبكة والنهاية المتوقعة','الممثلون','المشاهد'],'von der Handlung war ich enttäuscht'),('على ماذا اتفقا؟',['جمال المشاهد','قوة النهاية','سوء التمثيل'],'Da stimme ich dir zu')],
n='handeln von = يتحدث عن;vorhersehbar = متوقع;die Szene = مشهد;die Landschaft = منظر طبيعي;*die Leinwand = شاشة السينما',
z=['*spannend* للشيء المشوّق و*gespannt* لمن ينتظر بشوق: *Ich bin gespannt auf das Ende*.','في كثير من المتاحف الدخول مجاني أو مخفّض في يوم محدد من الشهر. اسأل: *Gibt es freien Eintritt?*','*Ich fand den Film gut* أكثر طبيعية من *Der Film war gut* حين تعبّر عن رأيك.']),
]
