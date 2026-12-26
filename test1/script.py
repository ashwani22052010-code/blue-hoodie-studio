"""Test scene: people who really live, look, talk and cry. One narrator."""
RAW='''
t01|warm, lively storyteller|सुबह के पौने आठ। स्कूल के बाहर पूरा मोहल्ला जाग चुका है।
t02|friendly, curious|पार्थु ने पूछा, केशु, आज इतना चुप क्यों है?
t03|low, hiding something|कुछ नहीं… बस ऐसे ही।
t04|soft, nervous confession|घर आकर केशु ने हिम्मत की। मम्मी… आपका वाला कप, मुझसे टूट गया।
t05|gentle, caring|मम्मी ने उसकी तरफ़ देखा। तुझे चोट तो नहीं लगी?
t06|voice breaking, tender|नहीं… पर वो कप नानी का था ना? मुझे पता है, आपको वो कितना पसंद था।
t07|loving, smiling|अरे पागल। कप तो फिर आ जाएगा। तू… इधर आ।
t08|quiet, moved, slow|उस पल केशु को लगा… वो कितना छोटा है। और मम्मी की हथेली… कितनी बड़ी।
'''
L=[dict(zip(('id','who','how','tx'),(lambda a:(a[0],'n',a[1],a[2]))(r.split('|')))) for r in RAW.strip().split('\n')]
VOICES={}; SPEED=dict(n=1.0); PAUSE=dict(t03=.6,t04=.5,t06=.7,t07=.6,t08=.7); PITCH={}
