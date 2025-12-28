import csv
date = 'date'
third ='third'
advance = 'advance'
with open('ggvh.csv') as cf:
    table = csv.reader(cf)
    for row in table:
        if(len(row[0])>0):
            outstr ='{0}  , {1} , {2}'
            print(outstr.format(date,advance,third))
            date = row[0]
        if(row[1]=='Third'):
            third = row[4]
        #before 2009 third is called final
        if(row[1]=='Final'):
            third = row[4]
        if(row[1]=='Advance'):
            advance = row[4]
