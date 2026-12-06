#1.search()

# import re 
# text = "python is easy, python is powerfull"
# res1 = re.search("python",text)
# print(res1)
# res2 = re.search("Java",text)
# print(res2)

#2.findall()
# import re 
# text = "python is easy, python is powerfull"
# res1 = re.findall("python",text)
# print(res1)
# res2 = re.findall("Java",text)
# print(res2)

#3.sub
# import re 
# text = "python is easy, python is powerfull"
# res1 = re.sub("python","Java",text)
# print(res1)

#4.fullmatch()
# import re
# res = re.fullmatch("abc","abc")
# print(res)

# import re
# res = re.fullmatch("abc","abcd")
# print(res)

#Meta characters
#1.dot(.)
# import re
# text = "Hello World"
# res = re.search(r"H.llo",text)
# if res !=  None:
#     print("Match found")
# else:
#     print("Match not found")

# import re
# text = "I love python"
# res = re.search(r"I.lovz",text)
# if res !=  None:
#     print("Match found")
# else:
#     print("Match not found")

#2.caret(^)outside the square bracket
# import re
# text = "I love python"
# res = re.search(r"^py",text)
# print(res)

# import re
# text = "python"
# res = re.search(r"^py",text)
# print(res)

#^inside the square bracket
# import re
# s = "py'th\"o(e>.m"
# res = re.sub(r"[^A-Za-z0-9]","",s)
# print(res)

# import re
# s = "python123@$#"
# res = re.sub(r"[^0-9]","",s)
# print(res)

# import re
# s = "python123@#$"
# res = re.sub(r"[^A-Za-z]","",s)
# print(res)

#4.$-dollar

# re.findall(r"end$","this is the end")


# #5.star(*)
# print(re.findall(r"ab*"," a ab abb abbb"))

# #6.plus(+)
# print(re.findall(r"ab+"," a ab abb abbb"))

# #7.question mark(?)
# print(re.findall(r"colou?r","color colour"))

# #8.qurly braces{}
# print(re.findall(r"a{2}","a aa aaa aaaa"))
# print(re.findall(r"a{2,3}","a aa aaa aaaa"))

#9.squre braces[]
#print(re.findall(r"[abc]","apple banana cat"))
# text = "Hello  WORLD Python"
# res = re.findall(r"[A-Z]",text)
# print(res)

# #10.pipe(|)
# print(re.findall(r"cat|dog","cat dog tiger"))

# #11.parenthesis()
# print(re.findall(r"(ab)+","ab abab ababab"))

#creating special sequence
import re
# text = "This ##is A## string $$ 12345 %%specials$$char## 6789  this 456 90"
# print(re.findall(r"\d+",text))
# print(re.findall(r"\D+",text))
# print(re.findall(r"\w+",text))
# print(re.findall(r"\W+",text))
# print(re.findall(r"\s+",text))
# print(re.findall(r"\S+",text))

#validating Date
# date1 = "05-09-2026"
# res = re.fullmatch(r"\d{2}[-/]\d{2}[-/]\d{4}",date1)
# if res!=None:
#     print("Valid Date")
# else:
#     print("Invalid Date")

# date2 = "45-13-2026"
# res = re.fullmatch(r"\d{2}[-/]\d{2}[-/]\d{4}",date2)
# if res!=None:
#     print("Valid Date")
# else:
#     print("Invalid Date")

# date1 = "05-09-2026"
# res1 = re.fullmatch(r"0[1-9]|1[0-9]|2[0-9]|3[0-1])[-/](0[1-9]|1[0-2])[-/]/d{4}",date1)

# res2 = re.fullmatch(r"(0[1-9]|[1-2]\d|3[0-1])[-/](0[1-9]|1[0-2])[-/]\d{4}",date1)
# if res!=None:
#     print("Valid Date")
# else:
#     print("Invalid Date")

#validate Email
# email = "pyspiders_2026@py_btm.edu"
# res = re.search(r"[A-Za-z0-9]+@[A-Za-z-]+\.(com|in|edu|org)",email)
# if res!=None:
#     print("Valid Mail")
# else:
#     print("Invalid Mail")

# e1 = "Anamika.1996@gmail.com"
# r_pat = r'^[A-Za-z0-9_]+[A-Za-z0-9_.]*@[A-Za-z0-9]+\.(com|in|edu|org)$'
# res = re.fullmatch(r_pat,e1)
# if res!=None:
#     print("Valid Mail")
# else:
#     print("Invalid Mail")

#validating phone number
n1 = "+1 987 657 3210"
n2 = "+12-987-657-3210"
n3 = "+123-987-657-3210"
res = re.fullmatch(r"\+?\d{1,3}[\s-]?\d{3}[\s-]?\d{3}[\s-]?\d{4}",n3)
if res!=None:
    print("Valid  ph-number")

else:
    print("invalid ph number")








