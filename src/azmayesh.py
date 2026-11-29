import csv

# n=int(input())
dade=[]
f_names=[]
def CREATE(order:list):
    with open(f'{order[2]}.csv' , 'w', newline='') as file:
        classes=[]
        unique=[]
        order_1 = " ".join(order[3:])
        order_class=order_1[1:-1]
        order_class=order_class.split(',')
        for i in order_class:
            i=i.split()
            if i[1]=='UNIQUE' :
                classes.append(i[2])
                unique.append(i[0])
            else:
                classes.append(i[1])
        headger= order_1[1:-1]
        for f_data in headger.split(','):
            f_names.append(f_data.split()[0])
        writer=csv.writer(file)
        writer.writerow(f_names)
    with open(f'{order[2]}.txt','w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=classes)
        writer.writeheader()
    with open('unique.txt','w',newline='') as file:
        writer=csv.DictWriter(file,fieldnames=unique)
        writer.writeheader()
    x=0
    with open('schema.txt','w',newline='') as file:
        file.write(order[2])
        file.write('\n')
        for i in f_names:
            file.write(i)
            file.write(' ')
            file.write(classes[x].upper())
            x+=1
            file.write('\n')
    order=''



def INSERT(order: list):
    order_1 = ' '.join(order[4:])
    row=order_1[1:-1]
    data=[]
    for field in row.split(','):
        if field[0]=='"':
            data.append(field[1:-1])
        else:
            data.append(field)              #تصحیح داده خروجی
    classes=[]
    with open(f'{order[2]}.txt','r') as file:
        writer=csv.DictReader(file)
        for i in writer.fieldnames:
            classes.append(i)               #کلاس هر ستون را در یک لیست قرار میدهیم
        if len(classes)==len(data):         #تعداد داده...
            final=[]
            flag=False
            for i in range(len(data)):
                if classes[i]=="string" or classes[i]=="str":
                    if type(data[i])==str:
                        final.append(str(data[i]))
                        flag=True
                    else:
                        print('ERROR!! THE INPUTS CLASS TYPES ARE INCORRECT')
                        flag=False
                        main(order)
                
                elif classes[i]=="int" or classes[i]=="Int":
                    if  data[i].isdigit():
                        final.append(int(data[i]))
                        flag=True
                    else:
                        print('ERROR!! THE INPUTS CLASS TYPES ARE INCORRECT')
                        flag=False
                        main(order)

                # elif classes[i]=="float":
                elif '.' in data[i]:
                    if data[i].split('.')[0].isdigit() and data[i].split('.')[1].isdigit():
                        final.append(float(data[i]))
                        flag=True
                    else:
                        print('ERROR!! THE INPUTS CLASS TYPES ARE INCORRECT')
                        flag=False
                        main(order)
            if flag==True:
                unique=[]
                with open('unique.txt','r',newline='') as file:
                    csvfile=csv.DictReader(file)
                    for i in csvfile.fieldnames:
                        unique.append(i)
                with open(f'{order[2]}.csv','r',newline='') as file:                  #وارد نکردن داده تکراری
                    csvfile=csv.DictReader(file)
                    for row in csvfile:
                        for i in range(len(unique)):
                            if row[unique[i]] in data:
                                print('ERROR!! THE ENTERD COLUMN ALREADY EXISTS!')
                                main(order)
                        
            if flag==True:
                with open(f'{order[2]}.csv', 'a' , newline='',encoding="utf-8") as file:
                    writer = csv.writer(file)
                    writer.writerow(data)
                    dade.append(data)                                    #اگر تایپ ورودی هماهنگ باشد ردیف را وارد فایل میکند
        else:
            print('ERROR!! THE QUANTITY OF COLUMNS DOES NOT MATCH!')
            main(order)
    order=''
    
          
def SELECT(order:list):
    topic=[]
    classes=[]
    with open(f'{order[3]}.csv','r') as file:
        dict_csv=csv.DictReader(file)
        for i in dict_csv.fieldnames:
            topic.append(i)
    with open(f'{order[3]}.txt','r') as file:
        dict_csv=csv.DictReader(file)
        for i in dict_csv.fieldnames:
            classes.append(i)
    topic_dict={}
    for i in range(len(classes)):
        topic_dict[topic[i]]=classes[i]
    
    with open(f'{order[3]}.csv','r',newline='') as file:
        condition = " ".join(order[5:])
        result_select=[]
        result_second={}
        list_2=[]
        flag_2=True
        flag_1=True
        dict_csv = csv.DictReader(file)
        if order[1]=='*':
            if '>' in condition:
                condition = condition.split('>')
                if condition[1].isalpha()==False:
                    if '.' in condition[1]:
                        condition.append(float(condition[1]))
                    else:
                        condition.append(int(condition[1]))
                    condition.pop(1)
                if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float):
                    for row in dict_csv:
                        if int(row[condition[0]])> int(condition[1]):
                            result_select.append(row)
                else:
                    flag_1=False
            elif '<' in condition:
                condition=condition.split('<')
                if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float):
                    for row in dict_csv:
                        if int(row[condition[0]])<int(condition[1]):
                            result_select.append(row)
                else:
                    flag_1=False
            elif '=' in condition:
                condition=condition.split('=')
                if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float)or(topic_dict[condition[0]]=="string" and type(condition[1])==str):
                    for row in dict_csv:
                        if row[condition[0]]==condition[1]:
                            result_select.append(row)
                else:
                    flag_1=False
            if flag_1==True:
                print(result_select)
            elif flag_1==False:
                print('ERROR!! THE TYPE OF INPUTS ARE WRONG!')
                main(order)
        else:
            order_2 = order[1][1:-1].split(',')
            for i in order_2:
                if i not in topic:          #tedad column
                    flag_2=False

            if flag_2==True:                                            
                if '>' in condition:
                    condition = condition.split('>')
                    if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float):
                        for row in dict_csv:
                            for i in order_2:
                                if int(row[condition[0]])> int(condition[1]):
                                    result_second[i]=row[i]
                                    result_select.append(result_second)
                    else:
                        flag_1=False

                elif '<' in condition:
                    condition=condition.split('<')
                    if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float):
                        for row in dict_csv:
                            for i in order_2:
                                if int(row[condition[0]])<int(condition[1]):
                                    result_second[i]=row[i]
                                    result_select.append(result_second)
                    else:
                        flag_1=False

                elif '=' in condition:
                    condition=condition.split('=')
                    if (topic_dict[condition[0]]=='int'and type(condition[1])==int)or (topic_dict[condition[0]]=='float'and type(condition[1])==float)or(topic_dict[condition[0]]=="string" and type(condition[1])==str):
                        for row in dict_csv:
                            for i in order_2:
                                if row[condition[0]]==condition[1]:
                                    result_second[i]=row[i]
                                    result_select.append(result_second)
                    else:
                        flag_1=False
                if flag_1==True:
                    for i in result_select:
                        if i not in list_2:
                            list_2.append(i)
                    print(list_2)  
                elif flag_1==False:
                    print('ERROR!! THE TYPE OF INPUTS ARE WRONG!')
                    main(order)
            else:
                print('ERROR!! THE COLUMN ASKED FOR DOES NOT EXIST!')
                main(order)
    order=''

def main(order):
    order=order.split(' ')
    if order[0]=='CREATE' and order[1]=='TABLE':
        CREATE(order)
    elif order[0]=='INSERT' and order[1]=='INTO' and order[3]=='VALUES':
        INSERT(order)
    elif order[0]=='SELECT' and order[2]=='FROM'and order[4]=='WHERE':
        SELECT(order)
    else:
        print('ERROR!! THE INPUT ORDER IS NOT RIGHT!!')
        main(order)
    order=''
       
# while n!=0:
#     main()
#     n-=1