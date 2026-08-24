



for i in range(1,21):
    isPrime=True
    if(i<=1):
     isPrime=False
    c=2
    while(c*c<=i):
     
     if i%c==0:
       
       isPrime= False
     c=c+1

    if isPrime:
     print(i)

   
