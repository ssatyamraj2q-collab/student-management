students=[]
students1=[]
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def show(self):
      print("name:",self.name)
      print("marks:",self.marks)
def ser(na):
  if na.marks<=100 and na.marks>=90:
    na.show()
    print("Grade A")
  elif na.marks<=89 and na.marks>=80:
    na.show()
    print("Grade B")
  elif na.marks<=79 and na.marks>=70:
    na.show()
    print("Grade C")
  elif na.marks<=69 and na.marks>=60:
    na.show()
    print("Grade D")
  else:
    na.show()
    print("fail")
def ser1(na):
  if na["marks:"]<=100 and na["marks:"]>=90:
    print(na)
    print("Grade A")
  elif na["marks:"]<=89 and na["marks:"]>=80:
    print(na)
    print("Grade B")
  elif na["marks:"]<=79 and na["marks:"]>=70:
    print(na)
    print("Grade C")
  elif na["marks:"]<=69 and na["marks:"]>=60:
    print(na)
    print("Grade D")
  else:
    print(na)
    print("fail")
def ss(na):
  na=na.lower()
  f=False
  no=-1
  for i in students:
    if i.name==na:
      f=True
      no=no+1
      break
  return f,i,no
def s(na):
  na=na.lower()
  f=False
  no=-1
  for i in students1:
    if i["name:"]==na:
      f=True
      no=no+1
      break
  return f,i,no
  
while True:
 print("1.dictionary")
 print("2.class")
 user=input("enter:")
 if user.isdigit():
  user=int(user)
  if user<=2 and user>0:
   if user==1:
    print("1.add student")
    print("2.search student")
    print("3.find average")
    print("4.find highest marks")
    print("5.lowest marks")
    print("6.find student grade")
    u1=input("enter:")
    if u1.isdigit():
     u1=int(u1)
     if u1<=6 and u1>0:
      if u1==1:
       na1=input("name:")
       na1=na1.lower()
       ma1=input("marks:")
       if ma1.isdigit():
        ma1=int(ma1)
        if ma1>=1 and ma1<=100:
         students1.append(
          {"name:":na1,"marks:":ma1}
         )
         print("saved")
       else:
         print("invalid marks")
      elif u1==2:
       if len(students1)>=1:
        na2=input("name:")
        se1=s(na2)
        f,i,no=se1
        if f:
          print("founded")
          print(i)
        else:
          print("not founded")
       else:
         print("student not available")
      elif u1==3:
        if len(students1)>=1:
          t=0
          ts=0
          for i in students1:
            t=t+i["marks:"]
            ts=ts+1
          av=t/ts
          print("average:",av)
        else:
          print("no student available")
      elif u1==4:
        if len(students1)>=1:
          hm=0
          iii=[]
          for i in students1:
            if i["marks:"]>hm:
              hm=i["marks:"]
          for i in students1:
            if i["marks:"]==hm:
              iii.append(i)
          print("highest marks:",hm)
          print(iii)
        else:
          print("no student available")
      elif u1==5:
        if len(students1)>=1:
          lm=100
          ii1=[]
          for i in students1:
            if i["marks:"]<lm:
              lm=i["marks:"]
          for i in students1:
            if i["marks:"]==lm:
              ii1.append(i)
          print("lowest marks",lm)
          print(ii1)
      elif u1==6:
        if len(students1)>=1:
          n=input("name:")
          n=n.lower()
          f=False
          for i in students1:
            if i["name:"]==n:
              ser1(i)
              f=True
              break
          if not f:
            print("not found")
     
   if user==2:
    print("1.add student")
    print("2.search student")
    print("3.find average")
    print("4.find highest marks")
    print("5.find lowest mark")
    print("6.find student grade")
    user1=input("enter:")
    if user1.isdigit():
     user1=int(user1)
     if user1<=6 and user1>0:
      if user1==1:
       n1=input("name:")
       n1=n1.lower()
       m1=input("marks:")
       if m1.isdigit():
        m1=int(m1)
        if m1>=1 and m1<=100:
         a1=student(n1,m1)
         students.append(a1)
         print("saved")
       else:
         print("invalid marks")
      elif user1==2:
       if len(students)>=1:
         n2=input("name:")
         found=False
         for i in students:
           if i.name==n2:
             found=True
             break
           else:
             found=False
         if found:
           print("founded")
           i.show()
         else:
           print("not founded")
       else:
         print("students not available")
      elif user1==3:
        if len(students)>=1:
          t1=0
          ts1=0
          for i in students:
            t1=t1+i.marks
            ts1=ts1+1
          av1=t1/ts1
          print("average:",av1)
        else:
          print("no student available")
      elif user1==4:
        if len(students)>=1:
         hm1=0
         ii=[]
         for i in students:
          if i.marks>hm1:
            hm1=i.marks
         for i in students:
            if i.marks==hm1:
              ii.append(i)
         print("highest marks:",hm1)
         for i in ii:
          i.show()
        else:
          print("no student available")
      elif user1==5:
        if len(students)>=1:
          lm=100
          ii=[]
          for i in students:
            if i.marks<lm:
              lm=i.marks
          for i in students:
            if i.marks==lm:
              ii.append(i)
          print("lowest marks",lm)
          for i in ii:
            i.show()
      elif user1==6:
        if len(students)>=1:
          n1=input("name:")
          n1=n1.lower()
          f=False
          for i in students:
            if i.name==n1:
              ser(i)
              f=True
              break
          if not f:
            print("student not found")

       

