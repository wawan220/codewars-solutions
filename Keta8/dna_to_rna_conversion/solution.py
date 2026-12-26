def dna_to_rna(dna):
    rna=""
    for i in range(0,len(dna)):
        if dna[i]=="T":
            rna+="U"
        else:
            rna+=dna[i]
    return rna




#---------TEST---------
if __name__=="__main__":
    if dna_to_rna("TTTT")== "UUUU":
        print("test passed")
    else:
        print("test failed")

    if dna_to_rna("GCAT")== "GCAU":
        print("test passed")
    else:
        print("test failed")
    
    if dna_to_rna("GACCGCCGCC")== "GACCGCCGCC":
        print("test passed")
    else:
        print("test failed")