# જ્ઞાન સારથિ દૈનિક કરંટ અફેર્સ કિટ
- build.py: `python3 -I build.py content.py THEME photos_dir out_dir` → out_dir/p1..p7.jpg + all.pdf (1080x1350, 7 પેજ: કવર, 9 સમાચાર 2-2 કરીને, ઇતિહાસમાં આજે, ક્વિઝ).
- THEME 0-6: 0 કાળો-સોનેરી, 1 નેવી-કેસરી, 2 મરુન-ક્રીમ, 3 લીલો-સોનેરી, 4 જાંબલી-ગુલાબી, 5 ટીલ-કોરલ, 6 ચારકોલ-લાલ. રોજ અલગ.
- content.py ફોર્મેટ: content_sample.py જુઓ (DATE, DAY, N = બરાબર 9 સમાચાર, TODAY, Q = 9 પ્રશ્ન). દરેક N માં art = photos_dir માંનો ફોટો key (key.jpg); ફોટો ન હોય તો art.py નું ચિત્ર (gas, dholavira, wushu, radio, conf, island, rail, billiards, cricket, cal).
- dl.py: Wikimedia Commons ફોટા ડાઉનલોડ (ધીમું, rate-limit).
- ફોન્ટ: Anek Gujarati સિસ્ટમમાં હોવો જોઈએ (~/.fonts). લોગો: logo_gold.png (મહેશભાઈએ આપેલો મૂળ લોગો).
