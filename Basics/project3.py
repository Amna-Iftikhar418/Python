"""
Multiplication Table Generator (Python)

- Generates tables from 1 to 20
- Saves each table into separate file
- Uses file handling and loops
"""
def generatetable(n):
    table=""
    
    for i in range(1,11):
        table+=f"{n} X {i} = {n*i}\n"
    with open(f"tables/table_{n}.txt","w") as f:
        f.write(table)

for i in range(1,21):
    generatetable(i)