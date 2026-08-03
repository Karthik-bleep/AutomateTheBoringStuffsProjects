tableData = [['apples', 'oranges', 'cherries', 'banana'],
             ['Alice', 'Bob', 'Carol', 'David'],
             ['dogs', 'cats', 'moose', 'goose']]

def printtable(tabledata):
    for x in range(len(tableData)):
      for y in range(len(tabledata[x])):
         if y<3:
          print(tabledata[x][y],end=' ')
         else:
           print(tabledata[x][y],end='\n')

         


printtable(tableData)
 
