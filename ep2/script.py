"""Dada ji ki Jeb. id | who | how it is said | words.   n narrator, h the boy, d grandpa, a grandma, m mother, s little sister, k best friend"""
RAW='''
a01|n|warm, gentle storyteller|हर सुबह, दादा जी की जेब से एक टॉफ़ी निकलती है। तुम्हारे लिए।
a02|n|quieter, uneasy|पर आज… उनका हाथ जेब तक गया। और रुक गया।
a03|d|confused, polite, gentle|बेटा… तुम कौन हो?
a04|n|soft, serious|सोचो… अगर एक दिन, दादा जी तुम्हारा नाम ही भूल जाएँ?
a05|m|low, sad, holding back tears|डॉक्टर ने कहा था… यादें धीरे-धीरे चली जाएँगी।
b01|n|quiet, lonely|उस रात, तुम छत पर अकेले बैठे रहे।
b02|s|worried, very quiet|भैया… दादा जी मुझे भी भूल जाएँगे?
b03|a|soft, remembering, smiling|एक शाम है, जो वो कभी नहीं भूलते। पचास साल पुराना मेला। वहीं मिले थे हम।
b04|n|brightening, playful|और तुम्हारे दिमाग़ में… एक पागल सा ख़याल आया।
c01|h|determined, excited|मुझे एक पूरा मेला चाहिए। कल शाम तक!
c02|k|laughing, then ready|भाई, तू पागल है! …बता, करना क्या है?
c03|n|energetic, happy, fast|और फिर, पूरा मोहल्ला जुट गया!
c04|n|cheerful, fast, amused|किसी ने बत्तियाँ टाँगीं, किसी ने ढोल उठाया। और शेफ़ अंकल? वो तो पूरी रसोई ही उठा लाए!
d01|n|warm, slow|अगली शाम, पापा दादा जी का हाथ पकड़कर लाए।
d02|n|amazed, quiet|और पचास साल पुराना मेला… उनके सामने था।
d03|d|astonished, trembling with joy|ये… ये तो वही शाम है!
d04|d|tender, loving|सरला… तुमने आज भी वही शॉल पहनी है।
d05|n|moved, soft|दादी रो पड़ीं। पूरे एक साल बाद… उन्होंने उनका नाम लिया था।
d06|h|hopeful, voice shaking|और मैं, दादा जी? मैं कौन हूँ?
d07|n|very quiet, slow|दादा जी ने तुम्हें देखा। बहुत देर तक।
d08|d|sorry, helpless, gentle|माफ़ करना बेटा… याद नहीं आ रहा।
d09|n|soft, breaking a little|तुम मुस्कुरा दिए। क्योंकि तुम्हें… उनके सामने रोना नहीं था।
d10|d|kind, cheerful|अरे, ये रख लो! मैं रोज़ एक लेता हूँ… अपने पोते के लिए।
d11|d|proud, loving, smiling|बहुत प्यारा है वो। बिल्कुल… तुम्हारे जैसा।
d12|n|slow, deeply moved|वो तुम्हारा नाम भूल गए थे। तुम्हें… नहीं।
'''
L=[dict(zip(('id','who','how','tx'),r.split('|'))) for r in RAW.strip().split('\n')]
# a new voice is described in words and says one long sentence first; all later lines follow that sample
VOICES=dict(d=('A frail gentle Indian grandfather, almost eighty years old, slow, warm, deep, slightly trembling voice','बेटा, हमारे ज़माने में सुबह चार बजे उठ जाते थे। बड़ा अच्छा लगता था वो समय।'),a=('A kind old Indian grandmother around seventy five, soft, warm, aged woman voice','आ जाओ बच्चों, खाना लग गया है। आज मैंने तुम सबके लिए खीर बनाई है।'),s=('A cute little six year old Indian girl, high, sweet, innocent child voice','भैया, देखो ना! मेरी गुड़िया को भूख लगी है, जल्दी से कुछ दे दो।'))
SPEED=dict(n=1.04,h=1.,k=1.03,m=.98,d=.95,a=.97,s=1.); PAUSE=dict(d12=.8,d08=.7,d06=.6,a03=.6,a02=.7,b02=.6,d04=.6,d11=.7,d03=.55,d09=.6,c02=.5)
PITCH=dict(d=(75,160),a=(140,260),s=(220,420))
