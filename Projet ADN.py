squ = input('Write a sequence to analyse:')
squ = squ.upper()
ADN, ARN = [], []                                                                                    
total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
if total == len(squ) :
    if 'T' in squ and 'U' not in squ :
        for i in range (len(squ)) :
            ADN += squ[i]
        print('Your sequence is DNA')    
    elif 'U' in squ and 'T' not in squ :
        for i in range(len(squ)) :
            ARN += squ[i]
        print('Your sequence is RNA')
    elif 'U' in squ and 'T' in squ :
        print('Your sequence is wrong')
        squ = input('Write a valid sequence with U or T not both :' ).upper()
        total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
        while total != len(squ) or ('U' in squ and 'T' in squ) or ('U' not in squ and 'T' not in squ) :
            squ = input('Write a valid sequence with U or T not both :' ).upper()
            total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
        if 'T' in squ and 'U' not in squ :
            for i in range (len(squ)) :
                ADN += squ[i]
            print('Your sequence is DNA')
        elif 'U' in squ and 'T' not in squ :
            for i in range(len(squ)) :
                ARN += squ[i]
            print('Your sequence is RNA')
    elif 'U' not in squ and 'T' not in squ :
        print('Cette séquence ne permet pas de déterminer si c\'est un Arn ou un ADN')
        squ = input('Write a setence with U or T to determine if it\'s an RNA or DNA:').upper()
        total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
        while total != len(squ) or ('U' in squ and 'T' in squ) or ('U' not in squ and 'T' not in squ) :
            squ = input('Write a sequence with U or T to determine if it\'s an RNA or DNA:').upper()
            total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
        if 'T' in squ and 'U' not in squ :
            for i in range (len(squ)) :
                ADN += squ[i]
            print('Your sequence is DNA')
        elif 'U' in squ and 'T' not in squ :
            for i in range(len(squ)) :
                ARN += squ[i]
            print('Your sequence is RNA')
elif total != len(squ) :
    print('Your sequence is wrong')
    squ = input('Write a valid sequence with U or T not both :' ).upper()
    total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
    while total != len(squ) or ('U' in squ and 'T' in squ) or ('U' not in squ and 'T' not in squ) :
        squ = input('Write a valid sequence:' ).upper()
        total = squ.count('A') + squ.count('T') + squ.count('C') + squ.count('G') + squ.count('U')
    if 'T' in squ and 'U' not in squ :
        for i in range (len(squ)) :
            ADN += squ[i]
        print('Your sequence is DNA')
    elif 'U' in squ and 'T' not in squ :
        for i in range(len(squ)) :
            ARN += squ[i]
        print('Your sequence is RNA')
if ADN :
   ARN = "".join(ADN).replace('T', 'U')
   print('This is the transcription of your DNA : ', ARN)
elif ARN :
    ADN = "".join(ARN).replace('U', 'T')
    print('This is the reverse transcription of your RNA : ', ADN)
ADNcomp = ""
if ADN or ADNcomp :
    for i in range(len(ADN)) :
        if ADN[i] == 'A' :
            ADNcomp += ADN[i].replace("A",'T')
        elif ADN[i] == 'T' :
            ADNcomp += ADN[i].replace("T",'A')
        elif ADN[i] == 'C' :
            ADNcomp += ADN[i].replace("C",'G')
        elif ADN[i] == 'G' :
            ADNcomp += ADN[i].replace("G",'C')
    print('This is the complementary DNA : ', ADNcomp)
ser = ["UCU","UCC","UCA","UCG","AGU","AGC"]
phe, tyr, his = ['UUU','UUC'], ['UAU','UAC'], ['CAU','CAC']
leu, trp = ['UUA','UUG','CUU','CUC','CUA','CUG'], ['UGG']
ile, val = ['AUU','AUC','AUA'], ['GUU','GUC','GUA','GUG']
pro, thr = ['CCU','CCC','CCA','CCG'], ['ACU','ACC','ACA','ACG'] 
gln, asn, lys = ['CAA','CAG'], ['AAU','AAC'], ['AAA','AAG']
asp, glu, cys = ['GAU','GAC'], ['GAA','GAG'], ['UGU','UGC']
arg = ['CGU','CGC','CGA','CGG','AGA','AGG']
gly, ala = ['GGU','GGC','GGA','GGG'], ['GCU','GCC','GCA','GCG']
met, stop = ['AUG'], ['UAA','UAG','UGA']
proteine = []
if ARN :
    ARNm = "".join(ARN)
    start = ARNm.find('AUG')
    if start == -1 :
        print('pas de codon initiateur')
    else :
        proteine.append('Met')
        for i in range(start + 3,len(ARNm)-2, 3):
            codon = ARNm[i:i+3]
            if codon in gly :
                proteine.append('Gly')
            elif codon in ser :
                proteine.append('Ser')
            elif codon in phe :
                proteine.append('Phe')
            elif codon in tyr :
                proteine.append('Tyr')
            elif codon in his :
                proteine.append('His')
            elif codon in leu :
                proteine.append('Leu')
            elif codon in ile :
                proteine.append('Ile')
            elif codon in val :
                proteine.append('Val')
            elif codon in pro :
                proteine.append('Pro')
            elif codon in thr :
                proteine.append('Thr')
            elif codon in gln :
                proteine.append('Gln')
            elif codon in asn :
                proteine.append('Asn')
            elif codon in lys :
                proteine.append('Lys')
            elif codon in asp :
                proteine.append('Asp')
            elif codon in glu :
                proteine.append('Glu')
            elif codon in cys :
                proteine.append('Cys')
            elif codon in arg :
                proteine.append('Arg')
            elif codon in ala :
                proteine.append('Ala')
            elif codon in trp :
                proteine.append('Trp')
            elif codon in met :
                proteine.append("Met")
            elif codon in stop :
                break
    print('This sequence generate this proteine :', proteine)