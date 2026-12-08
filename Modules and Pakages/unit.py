#1.Direct impoprt 
import demo1
demo1.add(12, 4)
print(demo1.a)
print(demo1.sub(12, 3))

#2.From module Name import Members
from demo1 import sub
from demo1 import add
from demo1 import a
add(12, 4)
sub(12, 3)
print(a)

#3.From module Name import Members

