def cipher(itext, orientation,k):
 list_n=[]
 left_list=[]
 right_list=[]
 result_left=""
 result_right=""
 for i in range(len(itext)):
  a=ord(itext[i])
  list_n.append(a)
  
 for j in list_n:
     left_list.append(j-k)
     result_left=''.join(map(chr, left_list))
     right_list.append(j+k)
     result_right=''.join(map(chr, right_list))

 if(orientation==1):
    print(result_left)
    
 if(orientation==2):
    print(result_right)  

 
if __name__=='__main__':
 text_in=input("enter string value\n")
 ori=int(input("enter 1 for left orientation & 2 for right orientation\n"))
 k_in=int(input("enter the value for shift\n"))
 cipher(text_in, ori, k_in)




