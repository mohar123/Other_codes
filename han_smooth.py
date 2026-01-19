def han_smoother(inx,window_len=30):
    x = np.ma.masked_invalid(inx)
    
    msk = np.ma.getmask(x)

    s = x * 0.0
    sz = s.size
    w=np.hanning(window_len)

    for i in np.arange(sz):
        st = max([0,i-window_len/2])
        stcor=(window_len/2)-min([window_len/2,i])+1
        en = min([sz-1, st+window_len-stcor])
        wst=stcor-1
        wen=min([window_len/2,sz-i])+(window_len/2 - 1)
        #print(st,en,wst,wen)
        #print(st,en,en-st)
        if (np.isfinite(inx[i])):
            crms = x[st:en]
            cmsk = np.ma.getmask(crms)
            cwin = w[wst:wen]
            #print(cmsk,crms,cwin)

            cwin = np.ma.array(cwin,mask=cmsk)
            
            cwin = cwin/cwin.sum()
            for cw,rs in zip(cwin,crms):
                if (np.isfinite(rs)):
                    s[i] = s[i] + cw*rs
        else:
            s[i] = float('NaN')
        
            
    return s
